#!/usr/bin/env swift
import Foundation
import PDFKit
import AppKit

// Lekkie narzędzie CLI do oszczędnego (tokenowo) korzystania z PDF-ów w materialy/.
// Użycie:
//   swift narzedzia/pdf_slajd.swift text <plik.pdf> <strony>        (np. 16-19 lub 2-6,14-19)
//   swift narzedzia/pdf_slajd.swift render <plik.pdf> <strona> [out.png]
//   swift narzedzia/pdf_slajd.swift search <fraza> [--all]

struct ScopeRule {
    let file: String
    let include: [ClosedRange<Int>]
}

// Wyłącznie slajdy obowiązujące na PTC cz. 2 (bez mikrokodu, DRAM, Cache/CAM i cz. 1).
let ptc2Scope: [ScopeRule] = [
    ScopeRule(file: "liczniki.pdf", include: [1...52]),
    ScopeRule(file: "PTCw3_25.pdf", include: [26...30, 33...43]),
    ScopeRule(file: "PTCW4_26.pdf", include: [1...31]),
    ScopeRule(file: "automaty.pdf", include: [1...41]),
    ScopeRule(file: "ptc_w5_26swp.pdf", include: [1...38, 46...53]),
    ScopeRule(file: "ptc_cw5-6_26.pdf", include: [1...38, 58...63, 67...73, 75...98]),
    ScopeRule(file: "ptcw_14_25v.pdf", include: [2...2, 13...22]),
    ScopeRule(file: "PTCw_pamiec_25.pdf", include: [2...6, 14...19]),
    ScopeRule(file: "przykladowe zadania 2026.pdf", include: [2...4]),
]

let scriptURL = URL(fileURLWithPath: CommandLine.arguments[0]).standardizedFileURL
let projectRootURL = scriptURL.deletingLastPathComponent().deletingLastPathComponent()

func resolvePDF(_ arg: String) -> URL? {
    let fm = FileManager.default
    let candidates = [
        arg,
        projectRootURL.appendingPathComponent("materialy").appendingPathComponent(arg).path,
        "materialy/\(arg)",
    ]
    for path in candidates {
        if fm.fileExists(atPath: path) {
            return URL(fileURLWithPath: path)
        }
    }
    return nil
}

func isInScope(fileName: String, page: Int) -> Bool {
    guard let rule = ptc2Scope.first(where: { $0.file == fileName }) else { return false }
    return rule.include.contains { $0.contains(page) }
}

func parsePages(_ spec: String, maxPage: Int) -> [Int] {
    var result: [Int] = []
    for part in spec.split(separator: ",") {
        let trimmed = part.trimmingCharacters(in: .whitespaces)
        if trimmed.contains("-") {
            let bounds = trimmed.split(separator: "-").compactMap { Int($0) }
            if bounds.count == 2, bounds[0] <= bounds[1] {
                for p in bounds[0]...bounds[1] where p >= 1 && p <= maxPage {
                    result.append(p)
                }
            }
        } else if let p = Int(trimmed), p >= 1 && p <= maxPage {
            result.append(p)
        }
    }
    return result
}

func cleanText(_ raw: String) -> String {
    raw.components(separatedBy: .newlines)
        .map { $0.trimmingCharacters(in: .whitespaces) }
        .filter { !$0.isEmpty }
        .joined(separator: "\n")
}

func cmdText(fileArg: String, pagesArg: String) {
    guard let url = resolvePDF(fileArg), let doc = PDFDocument(url: url) else {
        fputs("Błąd: nie znaleziono PDF '\(fileArg)'\n", stderr)
        exit(1)
    }
    let name = url.lastPathComponent
    let pages = parsePages(pagesArg, maxPage: doc.pageCount)
    if pages.isEmpty {
        fputs("Błąd: niepoprawny zakres stron '\(pagesArg)' (plik ma \(doc.pageCount) str.)\n", stderr)
        exit(1)
    }
    for p in pages {
        let warn = isInScope(fileName: name, page: p) ? "" : " [UWAGA: poza zakresem PTC cz. 2]"
        print("=== \(name) : slajd \(p)/\(doc.pageCount)\(warn) ===")
        let txt = cleanText(doc.page(at: p - 1)?.string ?? "")
        print(txt.isEmpty ? "(brak warstwy tekstowej — użyj trybu render)" : txt)
    }
}

func cmdRender(fileArg: String, pageArg: String, outArg: String?) {
    guard let url = resolvePDF(fileArg), let doc = PDFDocument(url: url) else {
        fputs("Błąd: nie znaleziono PDF '\(fileArg)'\n", stderr)
        exit(1)
    }
    guard let p = Int(pageArg), p >= 1, p <= doc.pageCount, let page = doc.page(at: p - 1) else {
        fputs("Błąd: niepoprawny numer strony '\(pageArg)' (zakres 1-\(doc.pageCount))\n", stderr)
        exit(1)
    }
    let scale: CGFloat = 150.0 / 72.0
    let bounds = page.bounds(for: .mediaBox)
    let width = Int(bounds.width * scale)
    let height = Int(bounds.height * scale)

    guard let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: width,
        pixelsHigh: height,
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    ) else {
        fputs("Błąd: nie udało się utworzyć bitmapy\n", stderr)
        exit(1)
    }

    NSGraphicsContext.saveGraphicsState()
    if let ctx = NSGraphicsContext(bitmapImageRep: rep) {
        NSGraphicsContext.current = ctx
        let cg = ctx.cgContext
        cg.setFillColor(NSColor.white.cgColor)
        cg.fill(CGRect(x: 0, y: 0, width: width, height: height))
        cg.scaleBy(x: scale, y: scale)
        page.draw(with: .mediaBox, to: cg)
    }
    NSGraphicsContext.restoreGraphicsState()

    guard let pngData = rep.representation(using: .png, properties: [:]) else {
        fputs("Błąd: nie udało się zakodować PNG\n", stderr)
        exit(1)
    }

    let base = url.deletingPathExtension().lastPathComponent
    let outPath = outArg ?? "/tmp/ptc_\(base)_s\(p).png"
    do {
        try pngData.write(to: URL(fileURLWithPath: outPath))
        let warn = isInScope(fileName: url.lastPathComponent, page: p) ? "" : " [UWAGA: poza zakresem PTC cz. 2]"
        print("\(outPath) (\(width)x\(height), \(pngData.count / 1024) KB)\(warn)")
    } catch {
        fputs("Błąd zapisu \(outPath): \(error)\n", stderr)
        exit(1)
    }
}

func cmdSearch(query: String, includeAll: Bool) {
    let needle = query.lowercased()
    var hits = 0
    let maxHits = 25

    let targets: [(String, [ClosedRange<Int>]?)]
    if includeAll {
        let fm = FileManager.default
        let rootMat = projectRootURL.appendingPathComponent("materialy").path
        let matDir = fm.fileExists(atPath: rootMat) ? rootMat : "materialy"
        let files = (try? fm.contentsOfDirectory(atPath: matDir))?
            .filter { $0.lowercased().hasSuffix(".pdf") }
            .sorted() ?? []
        targets = files.map { ($0, nil) }
    } else {
        targets = ptc2Scope.map { ($0.file, $0.include) }
    }

    for (fileName, ranges) in targets {
        guard let url = resolvePDF(fileName), let doc = PDFDocument(url: url) else { continue }
        for idx in 0..<doc.pageCount {
            let p = idx + 1
            if let r = ranges, !r.contains(where: { $0.contains(p) }) { continue }
            let raw = doc.page(at: idx)?.string ?? ""
            let lower = raw.lowercased()
            if let range = lower.range(of: needle) {
                let offset = lower.distance(from: lower.startIndex, to: range.lowerBound)
                let start = max(0, offset - 35)
                let end = min(raw.count, offset + needle.count + 65)
                let sIdx = raw.index(raw.startIndex, offsetBy: start)
                let eIdx = raw.index(raw.startIndex, offsetBy: end)
                let snippet = String(raw[sIdx..<eIdx])
                    .replacingOccurrences(of: #"\s+"#, with: " ", options: .regularExpression)
                print("\(fileName):s\(p) — ...\(snippet)...")
                hits += 1
                if hits >= maxHits {
                    print("(limit \(maxHits) trafień — zawęź frazę)")
                    return
                }
            }
        }
    }
    if hits == 0 {
        print("Brak trafień dla '\(query)'\(includeAll ? "" : " w zakresie PTC cz. 2 (spróbuj --all)").")
    }
}

let args = CommandLine.arguments
guard args.count >= 3 else {
    fputs("""
    Użycie:
      swift narzedzia/pdf_slajd.swift text <plik.pdf> <strony>
      swift narzedzia/pdf_slajd.swift render <plik.pdf> <strona> [out.png]
      swift narzedzia/pdf_slajd.swift search <fraza> [--all]
    \n
    """, stderr)
    exit(1)
}

switch args[1] {
case "text":
    guard args.count >= 4 else { exit(1) }
    cmdText(fileArg: args[2], pagesArg: args[3])
case "render":
    guard args.count >= 4 else { exit(1) }
    cmdRender(fileArg: args[2], pageArg: args[3], outArg: args.count >= 5 ? args[4] : nil)
case "search":
    let includeAll = args.contains("--all")
    let queryParts = args.dropFirst(2).filter { $0 != "--all" }
    cmdSearch(query: queryParts.joined(separator: " "), includeAll: includeAll)
default:
    fputs("Nieznana komenda: \(args[1])\n", stderr)
    exit(1)
}
