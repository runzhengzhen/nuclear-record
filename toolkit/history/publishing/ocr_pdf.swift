import Foundation
import PDFKit
import AppKit
import Vision

// Read-only original PDFs; OCR text is saved separately, page by page.
let tasks = try JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))) as! [[String:String]]
for task in tasks {
  let source = task["source"]!, output = task["output"]!
  guard let pdf = PDFDocument(url: URL(fileURLWithPath: source)) else { continue }
  let dir = URL(fileURLWithPath: output)
  try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
  for n in 0..<pdf.pageCount {
    let dest=dir.appendingPathComponent(String(format:"page_%04d.json",n+1))
    if let previous=try? Data(contentsOf:dest),let row=(try? JSONSerialization.jsonObject(with:previous)) as? [String:Any],row["status"] as? String == "ocr_completed_unverified" { continue }
    autoreleasepool {
      guard let page=pdf.page(at:n) else { return }
      let im=page.thumbnail(of:NSSize(width:1800,height:2500),for:.mediaBox)
      var rect=NSRect(origin:.zero,size:im.size)
      guard let cg=im.cgImage(forProposedRect:&rect,context:nil,hints:nil) else {return}
      let request=VNRecognizeTextRequest()
      request.recognitionLevel = .accurate
      request.recognitionLanguages = ["zh-Hans","en-US"]
      request.usesLanguageCorrection = false
      var errorMessage=""
      do {try VNImageRequestHandler(cgImage:cg).perform([request])} catch {errorMessage=String(describing:error)}
      let observations=request.results ?? []
      let lines=observations.compactMap{$0.topCandidates(1).first}
      let record:[String:Any]=["page":n+1,"source":source,"status":errorMessage.isEmpty ? "ocr_completed_unverified":"ocr_error","text":lines.map{$0.string}.joined(separator:"\n"),"mean_confidence":lines.isEmpty ? 0:lines.map{Double($0.confidence)}.reduce(0,+)/Double(lines.count),"error":errorMessage]
      if let data=try? JSONSerialization.data(withJSONObject:record,options:[.sortedKeys]) {try? data.write(to:dest,options:.atomic)}
    }
    if (n+1)%20==0 {print("OCR \((source as NSString).lastPathComponent) \(n+1)/\(pdf.pageCount)");fflush(stdout)}
  }
  print("DONE \((source as NSString).lastPathComponent) \(pdf.pageCount)");fflush(stdout)
}
