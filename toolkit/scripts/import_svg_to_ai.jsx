#target illustrator
// The runner injects job_helpers.jsxinc before executing this script.
(function(){
    nrSavedDocuments();
    var job=nrReadJob(), svg=nrFile(job.source_svg), masterFile=nrFile(job.master_ai), out=nrFile(job.output_ai);
    if(job.allow_overwrite) nrFail("overwriting disabled");
    if(!svg.exists || !masterFile.exists || !out.parent.exists) nrFail("missing inputs/output directory");
    if(out.exists || out.fsName===masterFile.fsName || out.fsName===svg.fsName) nrFail("unsafe output");
    if(nrOpenAlready(svg) || nrOpenAlready(masterFile)) nrFail("job input already open; close it yourself first");
    nrFont(job.font_name); nrFont(job.body_font_name);
    var chart=null, master=null, completed=false;
    try {
        chart=app.open(svg); nrBoard(chart,job.expected_artboard_pt);
        master=app.open(masterFile);
        var logo=nrNamed(master,job.logo_group_name).duplicate(chart,ElementPlacement.PLACEATEND);
        logo.name=job.logo_group_name;
        if(job.logo_position_pt) logo.position=[job.logo_position_pt.x,job.logo_position_pt.y];
        if(job.watermark_group_name) {
            var watermark=nrNamed(master,job.watermark_group_name).duplicate(chart,ElementPlacement.PLACEATEND);
            watermark.name=job.watermark_group_name; watermark.opacity=5;
        }
        master.close(SaveOptions.DONOTSAVECHANGES); master=null;
        if(out.exists) nrFail("output appeared during import");
        var opts=new IllustratorSaveOptions(); opts.pdfCompatible=true;
        chart.saveAs(out,opts); completed=true;
    } finally {
        if(master) master.close(SaveOptions.DONOTSAVECHANGES);
        if(chart && !completed) chart.close(SaveOptions.DONOTSAVECHANGES);
    }
})();
