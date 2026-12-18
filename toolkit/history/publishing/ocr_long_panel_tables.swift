import Foundation
import Vision
import AppKit

let tasks = try JSONSerialization.jsonObject(with: Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))) as! [[String:String]]
for (index, task) in tasks.enumerated() {
    let dest = URL(fileURLWithPath: task["output"]!)
    if FileManager.default.fileExists(atPath: dest.path) { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = task["language"] == "en-US" ? ["en-US"] : ["zh-Hans", "en-US"]
    req.minimumTextHeight = 0.002
    req.usesLanguageCorrection = false
    do {
        try VNImageRequestHandler(url: URL(fileURLWithPath: task["source"]!)).perform([req])
        var lines: [[String:Any]] = []
        var tokens: [[String:Any]] = []
        for obs in req.results ?? [] {
            guard let c = obs.topCandidates(1).first else { continue }
            let box = obs.boundingBox
            lines.append(["text":c.string,"confidence":c.confidence,"x":box.minX,"y":1-box.midY,"w":box.width,"h":box.height])
            let ns = c.string as NSString
            let matches = try NSRegularExpression(pattern: "\\S+").matches(in:c.string,range:NSRange(location:0,length:ns.length))
            for match in matches {
                guard let range = Range(match.range,in:c.string) else {continue}
                let b = (try? c.boundingBox(for:range))?.boundingBox ?? box
                tokens.append(["text":String(c.string[range]),"confidence":c.confidence,"x":b.midX,"y":1-b.midY,"w":b.width,"h":b.height])
            }
        }
        let result: [String:Any] = ["source":task["source"]!,"status":"ocr_extracted_not_fully_manually_verified","lines":lines,"tokens":tokens]
        try JSONSerialization.data(withJSONObject:result,options:[.sortedKeys]).write(to:dest,options:.atomic)
    } catch { print("ERROR \(task["source"]!): \(error)") }
    print("OCR \(index+1)/\(tasks.count) \((task["source"]! as NSString).lastPathComponent)"); fflush(stdout)
}
