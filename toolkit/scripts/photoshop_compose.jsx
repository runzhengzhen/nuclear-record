/* Parameterized extraction of the historical patch-layer/crop/export recipe.
 * NR_PHOTOSHOP_JOB is injected by photoshop_mcp.mjs after preflight.
 * Existing input documents are not closed, saved or edited. */
(function () {
    if (typeof NR_PHOTOSHOP_JOB === 'undefined') { throw new Error('Missing composition job'); }
    var job = NR_PHOTOSHOP_JOB;
    var oldUnits = app.preferences.rulerUnits;
    var oldDialogs = app.displayDialogs;
    var previous = app.documents.length ? app.activeDocument : null;
    var opened = [];
    function getInput(path) {
        var file = new File(path);
        if (!file.exists) { throw new Error('Missing input: ' + path); }
        for (var i = 0; i < app.documents.length; i++) {
            var existing = app.documents[i];
            var existingPath = null;
            try { existingPath = existing.fullName.fsName; } catch (error) {}
            if (existingPath === file.fsName) {
                if (!existing.saved) { throw new Error('Input has unsaved changes: ' + path); }
                return existing;
            }
        }
        var document = app.open(file);
        opened.push(document);
        return document;
    }
    try {
        if ((new File(job.output_psd)).exists || (new File(job.output_png)).exists) {
            throw new Error('Output already exists');
        }
        app.preferences.rulerUnits = Units.PIXELS;
        app.displayDialogs = DialogModes.NO;
        var source = getInput(job.base_image);
        var doc = source.duplicate(job.document_name || 'Nuclear Record working copy', false);
        var regions = job.fill_regions || [];
        for (var r = 0; r < regions.length; r++) {
            app.activeDocument = doc;
            for (var p = 0; p < regions[r].polygon_px.length; p++) {
                if (regions[r].polygon_px[p][0] > doc.width.as('px') || regions[r].polygon_px[p][1] > doc.height.as('px')) {
                    throw new Error('Fill selection extends outside source canvas');
                }
            }
            var edit = doc.activeLayer.duplicate();
            edit.name = regions[r].layer_name;
            doc.activeLayer = edit;
            doc.selection.select(regions[r].polygon_px);
            if (regions[r].expand_px) { doc.selection.expand(regions[r].expand_px); }
            if (regions[r].feather_px) { doc.selection.feather(regions[r].feather_px); }
            try {
                var fill = new ActionDescriptor();
                fill.putEnumerated(charIDToTypeID('Usng'), charIDToTypeID('FlCn'), stringIDToTypeID('contentAware'));
                fill.putUnitDouble(charIDToTypeID('Opct'), charIDToTypeID('#Prc'), 100);
                fill.putEnumerated(charIDToTypeID('Md  '), charIDToTypeID('BlnM'), charIDToTypeID('Nrml'));
                executeAction(charIDToTypeID('Fl  '), fill, DialogModes.NO);
            } finally { doc.selection.deselect(); }
        }
        for (var i = 0; i < job.patches.length; i++) {
            var patch = getInput(job.patches[i].file);
            var layer = patch.activeLayer.duplicate(doc, ElementPlacement.PLACEATBEGINNING);
            layer.name = job.patches[i].layer_name;
        }
        app.activeDocument = doc;
        if (job.crop_px) {
            var box = job.crop_px;
            if (box[0] < 0 || box[1] < 0 || box[2] > doc.width.as('px') || box[3] > doc.height.as('px')) {
                throw new Error('Crop extends outside source canvas');
            }
            doc.crop(box);
        }
        var psd = new PhotoshopSaveOptions();
        psd.layers = true;
        doc.saveAs(new File(job.output_psd), psd, true, Extension.LOWERCASE);
        doc.saveAs(new File(job.output_png), new PNGSaveOptions(), true, Extension.LOWERCASE);
        return 'Saved PSD and PNG; layers=' + doc.layers.length + '; width_px=' + doc.width.as('px') +
            '; height_px=' + doc.height.as('px') + '; review_status=not_visually_reviewed';
    } finally {
        // Only close inputs opened by this job. The new working document remains open.
        try {
            for (var j = opened.length - 1; j >= 0; j--) { opened[j].close(SaveOptions.DONOTSAVECHANGES); }
        } finally {
            app.preferences.rulerUnits = oldUnits;
            app.displayDialogs = oldDialogs;
            if (previous) { app.activeDocument = previous; }
        }
    }
}());
