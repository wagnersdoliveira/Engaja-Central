// Uso: swift html2png.swift <arquivo.html> <saida.png> [largura] [altura]
import Cocoa
import WebKit

let args = CommandLine.arguments
let input = URL(fileURLWithPath: args[1])
let output = URL(fileURLWithPath: args[2])
let w = args.count > 3 ? Double(args[3])! : 1080
let h = args.count > 4 ? Double(args[4])! : 1080

class Shot: NSObject, WKNavigationDelegate {
    let view: WKWebView
    init(_ v: WKWebView) { view = v }
    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        // espera as imagens e fontes terminarem de carregar
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
            // o card fica centralizado: recorta exatamente o elemento .card
            webView.evaluateJavaScript("(function(){var e=document.querySelector('.card')||document.body.firstElementChild||document.body;var r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()") { res, _ in
                let cfg = WKSnapshotConfiguration()
                if let r = res as? [Double] { cfg.rect = CGRect(x: r[0], y: r[1], width: r[2], height: r[3]) }
                cfg.snapshotWidth = NSNumber(value: w)
                webView.takeSnapshot(with: cfg) { img, err in
                    guard let img = img, let tiff = img.tiffRepresentation,
                          let rep = NSBitmapImageRep(data: tiff),
                          let png = rep.representation(using: .png, properties: [:]) else {
                        print("erro: \(String(describing: err))"); exit(1)
                    }
                    try! png.write(to: output)
                    print("salvo: \(output.path) (\(rep.pixelsWide)x\(rep.pixelsHigh))")
                    exit(0)
                }
            }
        }
    }
}

let app = NSApplication.shared
let web = WKWebView(frame: NSRect(x: 0, y: 0, width: w + 200, height: h + 200))
let shot = Shot(web)
web.navigationDelegate = shot
web.loadFileURL(input, allowingReadAccessTo: URL(fileURLWithPath: "/"))
DispatchQueue.main.asyncAfter(deadline: .now() + 60) { print("tempo esgotado"); exit(2) }
app.run()
