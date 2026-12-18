#target illustrator
// Apply only an explicit PostScript-name map, then save a new AI copy.
(function () {
    var job = nrReadJob(), input = nrFile(job.input_ai), out = nrFile(job.output_ai);
    if (input.alias) input = input.resolve();
    if (!input || !input.exists || !/\.ai$/i.test(input.fsName)) nrFail("existing AI input required");
    if (!/\.ai$/i.test(out.fsName) || !out.parent.exists || out.exists || out.alias || job.allow_overwrite) nrFail("new AI output required");
    if (nrOpenAlready(input)) nrFail("input is already open; close it yourself before font replacement");
    var map = job.font_map, from, count = 0, targets = {};
    if (!map || typeof map !== "object" || map instanceof Array) nrFail("font_map object required");
    for (from in map) if (Object.prototype.hasOwnProperty.call(map, from)) {
        if (!from.length || typeof map[from] !== "string" || !map[from].length || from === map[from]) nrFail("map must contain different nonempty PostScript font names");
        targets["font:" + from] = nrFont(map[from]); count++;
    }
    if (!count) nrFail("font_map must not be empty");
    var previous = app.documents.length ? app.activeDocument : null, doc = null, changes = [];
    try {
        doc = app.open(input);
        // Collect first; unavailable source attributes stop the entire operation.
        for (var t = 0; t < doc.textFrames.length; t++) {
            var frame = doc.textFrames[t];
            for (var c = 0; c < frame.characters.length; c++) {
                var attr = frame.characters[c].characterAttributes;
                var sourceName = attr.textFont.name;
                if (Object.prototype.hasOwnProperty.call(map, sourceName)) changes.push({attributes: attr, font: targets["font:" + sourceName]});
            }
        }
        if (!changes.length) nrFail("no characters match font_map; no output saved");
        for (var n = 0; n < changes.length; n++) changes[n].attributes.textFont = changes[n].font;
        if (out.exists || out.alias) nrFail("output appeared during replacement");
        var options = new IllustratorSaveOptions(); options.pdfCompatible = true;
        doc.saveAs(out, options);
    } finally {
        try { if (doc) doc.close(SaveOptions.DONOTSAVECHANGES); }
        finally { if (previous) app.activeDocument = previous; }
    }
    return "FONT_COPY_OK changed_characters=" + changes.length;
})();
