#target illustrator
(function(){
    nrSavedDocuments();
    var job=nrReadJob(), input=nrFile(job.output_ai), out=nrFile(job.output_png);
    if(!input.exists || !out.parent.exists || out.exists || job.allow_overwrite) nrFail("missing input or unsafe output");
    if(nrOpenAlready(input)) nrFail("AI is already open; save and close it yourself before export");
    var doc=app.open(input);
    try {
        nrBoard(doc,job.expected_artboard_pt);
        var options=new ExportOptionsPNG24();
        options.antiAliasing=true; options.transparency=false; options.artBoardClipping=true;
        var scale=typeof job.png_scale==='number' ? job.png_scale : 2;
        if(!isFinite(scale) || scale<=0 || scale>10) nrFail("invalid png_scale");
        options.horizontalScale=100*scale; options.verticalScale=100*scale;
        if(out.exists) nrFail("output appeared during export");
        doc.exportFile(out,ExportType.PNG24,options);
    } finally { doc.close(SaveOptions.DONOTSAVECHANGES); }
})();
