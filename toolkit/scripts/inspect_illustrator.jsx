#target illustrator
// Run through run_illustrator_jsx.sh, which injects job_helpers.jsxinc.
(function () {
    function encode(value) {
        if (value === null) return "null";
        if (typeof value === "string") return '"' + value.replace(/[\\"\x00-\x1f]/g, function (c) {
            var hex = c.charCodeAt(0).toString(16);
            return "\\u" + ("0000" + hex).slice(-4);
        }) + '"';
        if (typeof value === "number") return isFinite(value) ? String(value) : "null";
        if (typeof value === "boolean") return String(value);
        var parts = [], key;
        if (value instanceof Array) {
            for (key = 0; key < value.length; key++) parts.push(encode(value[key]));
            return "[" + parts.join(",") + "]";
        }
        for (key in value) if (Object.prototype.hasOwnProperty.call(value, key)) parts.push(encode(key) + ":" + encode(value[key]));
        return "{" + parts.join(",") + "}";
    }
    function color(c) {
        if (!c) return null;
        if (c.typename === "RGBColor") return [c.typename, c.red, c.green, c.blue];
        if (c.typename === "CMYKColor") return [c.typename, c.cyan, c.magenta, c.yellow, c.black];
        if (c.typename === "GrayColor") return [c.typename, c.gray];
        if (c.typename === "SpotColor") return [c.typename, c.spot.name, c.tint];
        return [c.typename];
    }
    function ancestors(item) {
        var result = [], parent = item.parent, depth = 0;
        while (parent && parent.typename !== "Document" && depth++ < 100) {
            result.push({type: parent.typename, name: parent.name || "", opacity: parent.opacity == null ? null : parent.opacity});
            parent = parent.parent;
        }
        return result;
    }
    var job = nrReadJob(), input = nrFile(job.input_ai), out = nrFile(job.output_report);
    if (input.alias) input = input.resolve();
    if (!input || !input.exists || !/\.ai$/i.test(input.fsName)) nrFail("existing AI input required");
    if (!/\.json$/i.test(out.fsName) || !out.parent.exists || out.exists || out.alias || job.allow_overwrite) nrFail("new JSON report required");
    if (nrOpenAlready(input)) nrFail("input is already open; close it yourself before inspection");
    var previous = app.documents.length ? app.activeDocument : null, doc = null;
    var report = {application_version: app.version, input_name: input.name,
        artboards: [], layers: [], texts: [], groups: [], fill_colors: []};
    try {
        doc = app.open(input);
        report.raster_items = doc.rasterItems.length;
        report.placed_items = doc.placedItems.length;
        report.path_items = doc.pathItems.length;
        for (var a = 0; a < doc.artboards.length; a++) report.artboards.push({index: a, bounds_pt: doc.artboards[a].artboardRect});
        for (var l = 0; l < doc.layers.length; l++) report.layers.push({name: doc.layers[l].name, visible: doc.layers[l].visible, locked: doc.layers[l].locked});
        for (var t = 0; t < doc.textFrames.length; t++) {
            var frame = doc.textFrames[t], styles = [], errors = 0;
            for (var c = 0; c < frame.characters.length; c++) {
                try {
                    var attr = frame.characters[c].characterAttributes;
                    var style = {font: attr.textFont.name, size_pt: attr.size, fill: color(attr.fillColor)};
                    var signature = encode(style), found = false;
                    for (var s = 0; s < styles.length; s++) if (styles[s].signature === signature) { styles[s].characters++; found = true; break; }
                    if (!found) styles.push({signature: signature, font: style.font, size_pt: style.size_pt, fill: style.fill, characters: 1});
                } catch (error) { errors++; }
            }
            for (var k = 0; k < styles.length; k++) delete styles[k].signature;
            report.texts.push({text: frame.contents, bounds_pt: frame.geometricBounds,
                hidden: frame.hidden, styles: styles, unreadable_characters: errors});
        }
        for (var g = 0; g < doc.groupItems.length; g++) {
            var group = doc.groupItems[g];
            if (group.name || group.parent.typename === "Layer") report.groups.push({name: group.name,
                bounds_pt: group.geometricBounds, opacity: group.opacity, hidden: group.hidden,
                clipped: group.clipped, items: group.pageItems.length, ancestors: ancestors(group)});
        }
        for (var p = 0; p < doc.pathItems.length; p++) if (doc.pathItems[p].filled) {
            var fill = color(doc.pathItems[p].fillColor), key = encode(fill), matched = false;
            for (var f = 0; f < report.fill_colors.length; f++) if (report.fill_colors[f].key === key) { report.fill_colors[f].count++; matched = true; break; }
            if (!matched) report.fill_colors.push({key: key, color: fill, count: 1});
        }
        for (var v = 0; v < report.fill_colors.length; v++) delete report.fill_colors[v].key;
        if (job.include_installed_fonts === true) {
            report.installed_fonts = [];
            for (var i = 0; i < app.textFonts.length; i++) report.installed_fonts.push({name: app.textFonts[i].name, family: app.textFonts[i].family, style: app.textFonts[i].style});
        }
        report.limitations = "Object inventory only; no automatic brand compliance, clipping/visual bounds or effective watermark opacity verdict. Keep report local: it contains artwork text.";
    } finally {
        try { if (doc) doc.close(SaveOptions.DONOTSAVECHANGES); }
        finally { if (previous) app.activeDocument = previous; }
    }
    if (out.exists || out.alias) nrFail("report appeared during inspection");
    out.encoding = "UTF-8";
    if (!out.open("w")) nrFail("cannot create report");
    try { if (!out.write(encode(report))) nrFail("cannot write report"); }
    finally { out.close(); }
    return "INSPECT_OK texts=" + report.texts.length;
})();
