(function () {
    // Photoshop 2021 ExtendScript has no native JSON object.
    return 'Photoshop ' + app.version + '; documents=' + app.documents.length;
}());
