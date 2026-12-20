import Foundation
import PDFKit
// usage: swift pdf2text.swift in.pdf out.txt   (writes "=== PAGE n ===" markers)
let a = CommandLine.arguments
guard a.count == 3, let d = PDFDocument(url: URL(fileURLWithPath: a[1])) else { print("cannot open"); exit(1) }
var o = ""
for i in 0..<d.pageCount { o += "=== PAGE \(i+1) ===\n" + (d.page(at: i)?.string ?? "") + "\n" }
try! o.write(toFile: a[2], atomically: true, encoding: .utf8)
print(a[2], d.pageCount, "pages", o.count, "chars")
