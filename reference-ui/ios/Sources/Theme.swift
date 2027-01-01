import SwiftUI
import UIKit

extension Color {
    init(hex: String) {
        let cleaned = hex.trimmingCharacters(in: CharacterSet.alphanumerics.inverted)
        var int: UInt64 = 0
        Scanner(string: cleaned).scanHexInt64(&int)
        let a, r, g, b: UInt64
        switch cleaned.count {
        case 8:
            a = (int >> 24) & 0xFF
            r = (int >> 16) & 0xFF
            g = (int >> 8) & 0xFF
            b = int & 0xFF
        default:
            a = 255
            r = (int >> 16) & 0xFF
            g = (int >> 8) & 0xFF
            b = int & 0xFF
        }
        self.init(.sRGB, red: Double(r) / 255, green: Double(g) / 255, blue: Double(b) / 255, opacity: Double(a) / 255)
    }
}

enum RefColor {
    static let pageBg = Color(hex: "FFF8F4")
    static let pageBgWarm = Color(hex: "FFF9F5")
    static let card = Color(hex: "FFFFFF")
    static let white = Color(hex: "FFFFFF")
    static let black = Color(hex: "000000")

    static let brandCoral = Color(hex: "FF6666")
    static let brandOrange = Color(hex: "FE884A")
    static let brandPurple = Color(hex: "895AB7")
    static let ctaStart = Color(hex: "E0533A")
    static let ctaEnd = Color(hex: "D9542B")

    static let accentText = Color(hex: "B7581F")
    static let pickedInk = Color(hex: "963C14")
    static let tabActive = Color(hex: "C15618")
    static let tabInactive = Color(hex: "6F87A4")
    static let ink = Color(hex: "241E2B")
    static let inkSecondary = Color(hex: "737373")
    static let danger = Color(hex: "C83F55")

    static let hairline = Color(hex: "F3E3E0")
    static let hairlineCool = Color(hex: "EBEBF0")
    static let dashedSoftPink = Color(hex: "FFE9EB")

    static let chipSelectedBg = Color(hex: "FFEFE5")
    static let chipSelectedBorder = Color(hex: "E88551")
    static let chipSelectedText = Color(hex: "963C14")
    static let chipPlainBorder = Color(hex: "E6E3E8")
    static let chipPlainBg = Color(hex: "FFFFFF")

    static let peachSoft = Color(hex: "FCF5EF")
    static let peachActionBg = Color(hex: "FFEBDE")
    static let peachActionText = Color(hex: "943A12")

    static let collectingRing = Color(hex: "EF7843")
    static let collectingSoft = Color(hex: "FFEFE5")
    static let collectingInk = Color(hex: "8A3D1D")
    static let plannedRing = Color(hex: "E1AC43")
    static let plannedSoft = Color(hex: "FFF7E2")
    static let plannedInk = Color(hex: "5F4A12")
    static let buildingRing = Color(hex: "5B86D6")
    static let buildingSoft = Color(hex: "EAF1FF")
    static let buildingInk = Color(hex: "274A86")
    static let liveRing = Color(hex: "68A077")
    static let liveSoft = Color(hex: "EBF6EC")
    static let liveInk = Color(hex: "2E6B43")

    static let successSoft = Color(hex: "E6F4EA")
    static let successInk = Color(hex: "275C37")
    static let joinedBg = Color(hex: "EAF6EC")
    static let joinedInk = Color(hex: "2A5E3A")
    static let selectedPillPeach = Color(hex: "FFE8DA")
    static let dateBlobPeach = Color(hex: "FFEDE2")
    static let eventBarOrange = Color(hex: "EF9666")
    static let eventBarGreen = Color(hex: "6EA57A")

    static let lavenderSoft = Color(hex: "F5EFFF")
    static let progressTrack = Color(hex: "E9DFF2")
    static let scriptPurple = Color(hex: "7D5A94")
    static let inputBg = Color(hex: "F7F7F8")
    static let privacyBoxBg = Color(hex: "FFF5ED")

    static let meBandTop = Color(hex: "FFF6D1")
    static let meBandBottom = Color(hex: "FFE6D8")
    static let meTitleBrown = Color(hex: "AA430D")
    static let meReportTop = Color(hex: "FF6666")
    static let meReportBottom = Color(hex: "FF884A")
    static let meContactTop = Color(hex: "FFF6D1")
    static let meContactBottom = Color(hex: "D3FFE4")
    static let whatsappGreen = Color(hex: "1F8A36")

    static let vipBannerTop = Color(hex: "FFECE2")
    static let savingsGoalBg = Color(hex: "FFE5C9")
    static let chipChildBorder = Color(hex: "EE8D5E")
    static let mintSoft = Color(hex: "E7F5EE")
    static let lavenderCard = Color(hex: "F3EDFA")
    static let skySoft = Color(hex: "EBF3FC")
    static let amberBadgeBg = Color(hex: "FFF0D6")
    static let amberBadgeInk = Color(hex: "8A5A12")
    static let coolChipBg = Color(hex: "F2F4F7")
    static let scrim = Color.black.opacity(0.45)
    static let shadowSoft = Color.black.opacity(0.05)

    static func tint(named name: String) -> Color {
        switch name {
        case "coral": return Color(hex: "FCE9E2")
        case "lavender": return Color(hex: "F1EAFB")
        case "mint": return Color(hex: "E4F5EC")
        case "sky": return Color(hex: "E5F1FB")
        default: return peachSoft
        }
    }

    static func tintInk(named name: String) -> Color {
        switch name {
        case "coral": return Color(hex: "B85115")
        case "lavender": return Color(hex: "6B4396")
        case "mint": return Color(hex: "2E6B43")
        case "sky": return Color(hex: "2D5A8A")
        default: return accentText
        }
    }

    static let ctaGradient = LinearGradient(
        gradient: Gradient(stops: [
            .init(color: Color(hex: "E0533A"), location: 0),
            .init(color: Color(hex: "D9542B"), location: 0.85)
        ]),
        startPoint: .leading,
        endPoint: .trailing
    )

    static let heroGradient = LinearGradient(
        colors: [Color(hex: "E0533A"), Color(hex: "FE884A")],
        startPoint: .topLeading,
        endPoint: .bottomTrailing
    )

    static let vipBannerGradient = LinearGradient(
        colors: [vipBannerTop, card],
        startPoint: .leading,
        endPoint: .trailing
    )

    static let meBandGradient = LinearGradient(
        colors: [meBandTop, meBandBottom],
        startPoint: .top,
        endPoint: .bottom
    )

    static let meReportGradient = LinearGradient(
        colors: [meReportTop, meReportBottom],
        startPoint: .leading,
        endPoint: .trailing
    )

    static let meContactGradient = LinearGradient(
        colors: [meContactTop, meContactBottom],
        startPoint: .leading,
        endPoint: .trailing
    )
}

enum RefRadius {
    static let tag: CGFloat = 8
    static let small: CGFloat = 12
    static let inner: CGFloat = 16
    static let card: CGFloat = 20
    static let group: CGFloat = 24
    static let sheetShoulder: CGFloat = 28
    static let sheetTop: CGFloat = 24
    static let field: CGFloat = 20
    static let pill: CGFloat = 50
}

enum RefSpace {
    static let s4: CGFloat = 4
    static let s8: CGFloat = 8
    static let s12: CGFloat = 12
    static let s16: CGFloat = 16
    static let s20: CGFloat = 20
    static let s24: CGFloat = 24
    static let s32: CGFloat = 32
    static let pageGutter: CGFloat = 16
    static let meGutter: CGFloat = 20
}

enum RefFontToken: CGFloat {
    case s11 = 11
    case s12 = 12
    case s13 = 13
    case s14 = 14
    case s16 = 16
    case s18 = 18
    case s20 = 20
    case s22 = 22
    case s28 = 28
    case s30 = 30
    case s34 = 34
}

extension Font {
    static let refAllowedSizes: [CGFloat] = [11, 12, 13, 14, 16, 18, 20, 22, 28, 30, 34]

    static func ref(size: CGFloat, weight: Font.Weight = .regular) -> Font {
        let snapped = refAllowedSizes.min(by: { abs($0 - size) < abs($1 - size) }) ?? 14
        return .system(size: snapped, weight: weight, design: .default)
    }

    static func ref(_ token: RefFontToken, weight: Font.Weight = .regular) -> Font {
        return .system(size: token.rawValue, weight: weight, design: .default)
    }
}

extension View {
    func refFont(_ token: RefFontToken, _ weight: Font.Weight = .regular) -> some View {
        self.font(.ref(token, weight: weight))
    }

    func cardStyle(radius: CGFloat = RefRadius.card, border: Color? = nil) -> some View {
        self
            .background(RefColor.card)
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
            .overlay(
                RoundedRectangle(cornerRadius: radius, style: .continuous)
                    .stroke(border ?? RefColor.hairlineCool, lineWidth: 1)
            )
    }
}

func uiImageForStem(_ stem: String) -> UIImage? {
    if let img = UIImage(named: stem) { return img }
    if let url = Bundle.main.url(forResource: stem, withExtension: "png"),
       let img = UIImage(contentsOfFile: url.path) { return img }
    if let enumerator = FileManager.default.enumerator(atPath: Bundle.main.bundlePath) {
        for case let file as String in enumerator where file.hasSuffix("\(stem).png") {
            if let img = UIImage(contentsOfFile: (Bundle.main.bundlePath as NSString).appendingPathComponent(file)) {
                return img
            }
        }
    }
    return nil
}

func refImage(_ stem: String) -> Image {
    if let ui = uiImageForStem(stem) {
        return Image(uiImage: ui)
    }
    return Image(systemName: "photo")
}

func statusLook(_ status: String) -> (label: String, ring: Color, soft: Color, ink: Color) {
    switch status {
    case "planned":
        return ("評估中", RefColor.plannedRing, RefColor.plannedSoft, RefColor.plannedInk)
    case "building":
        return ("決定做", RefColor.buildingRing, RefColor.buildingSoft, RefColor.buildingInk)
    case "live":
        return ("已推出", RefColor.liveRing, RefColor.liveSoft, RefColor.liveInk)
    default:
        return ("待整理", RefColor.collectingRing, RefColor.collectingSoft, RefColor.collectingInk)
    }
}

func districtLabel(_ code: String) -> String {
    switch code {
    case "central_and_western": return "中西區"
    case "wan_chai": return "灣仔區"
    case "kowloon_city": return "九龍城區"
    case "eastern": return "東區"
    case "southern": return "南區"
    case "yau_tsim_mong": return "油尖旺區"
    default: return code
    }
}
