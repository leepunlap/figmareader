import SwiftUI

struct TopBar<Trailing: View>: View {
    @EnvironmentObject var store: AppStore
    let title: String
    var showBack: Bool = true
    var showHomeDisc: Bool = true
    let trailing: Trailing

    init(title: String, showBack: Bool = true, showHomeDisc: Bool = true, @ViewBuilder trailing: () -> Trailing = { EmptyView() }) {
        self.title = title
        self.showBack = showBack
        self.showHomeDisc = showHomeDisc
        self.trailing = trailing()
    }

    var body: some View {
        ZStack {
            Text(title)
                .refFont(.s18, .semibold)
                .foregroundColor(RefColor.ink)
                .lineLimit(1)
                .frame(maxWidth: 230)
            HStack(spacing: 8) {
                if showBack {
                    Button { store.back() } label: {
                        Image(systemName: "chevron.left")
                            .font(.system(size: 20, weight: .semibold))
                            .foregroundColor(RefColor.ink)
                            .frame(width: 36, height: 40)
                            .contentShape(Rectangle())
                    }
                    .accessibilityLabel("返回")
                }
                Spacer()
                Button { store.goHome() } label: {
                    Image(systemName: "house")
                        .font(.system(size: 18, weight: .medium))
                        .foregroundColor(RefColor.accentText)
                        .frame(width: 36, height: 36)
                        .background(RefColor.card)
                        .clipShape(Circle())
                        .overlay(Circle().stroke(RefColor.hairline, lineWidth: 1))
                }
                .accessibilityLabel("回到首頁")
                trailing
            }
        }
        .padding(.horizontal, RefSpace.s12)
        .frame(height: 52)
        .background(RefColor.pageBg)
    }
}

struct TopBarPlain: View {
    @EnvironmentObject var store: AppStore
    let title: String
    var rightLabel: String? = nil
    var onRight: (() -> Void)? = nil

    var body: some View {
        HStack(spacing: 8) {
            Button { store.back() } label: {
                HStack(spacing: 2) {
                    Image(systemName: "chevron.left").font(.system(size: 20, weight: .semibold))
                    Text("返回").refFont(.s14)
                }
                .foregroundColor(RefColor.ink)
                .frame(width: 68, alignment: .leading)
            }
            Spacer()
            Text(title).refFont(.s18, .semibold).foregroundColor(RefColor.ink).lineLimit(1)
            Spacer()
            if let rightLabel = rightLabel, let onRight = onRight {
                Button(action: onRight) {
                    Text(rightLabel).refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 8).padding(.vertical, 6)
                        .background(RefColor.peachActionBg).clipShape(Capsule())
                }
                .frame(width: 68, alignment: .trailing)
            } else {
                Button { store.push("/proto/hub") } label: {
                    Text(L.t("common.directory", lang: store.lang)).refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 10).padding(.vertical, 6)
                        .background(RefColor.peachActionBg).clipShape(Capsule())
                }
                .frame(width: 68, alignment: .trailing)
            }
        }
        .padding(.horizontal, RefSpace.s12)
        .frame(height: 52)
        .background(RefColor.pageBg)
    }
}

struct BottomTabBar5: View {
    @EnvironmentObject var store: AppStore

    private func slot(key: String, icon: String, label: String, route: String, activeKey: String) -> some View {
        let active = activeKey == key
        return Button {
            store.goTab(route)
        } label: {
            VStack(spacing: 3) {
                Image(systemName: icon)
                    .font(.system(size: 22, weight: active ? .semibold : .regular))
                Text(label)
                    .refFont(.s11, active ? .semibold : .medium)
                    .lineLimit(1)
            }
            .foregroundColor(active ? RefColor.tabActive : RefColor.tabInactive)
            .frame(width: 64, height: 52)
            .contentShape(Rectangle())
        }
        .accessibilityLabel(label)
    }

    var body: some View {
        let activeKey = activeFor(path: store.currentRoute.path)
        let isEn = store.lang == .en
        ZStack(alignment: .bottom) {
            Rectangle()
                .fill(RefColor.card)
                .frame(height: 56)
                .frame(maxWidth: .infinity)
                .background(RefColor.card.ignoresSafeArea(edges: .bottom))
                .shadow(color: RefColor.shadowSoft, radius: 3, x: 0, y: -1)

            HStack(spacing: 0) {
                slot(key: "home", icon: "house", label: L.t("tab.home", lang: store.lang), route: "/proto/home", activeKey: activeKey)
                Spacer().frame(width: 4)
                slot(key: "discover", icon: "safari", label: L.t("tab.discover", lang: store.lang), route: "/proto/courses", activeKey: activeKey)
                Spacer(minLength: 0)
                slot(key: "task", icon: "shippingbox", label: L.t("tab.task", lang: store.lang), route: "/proto/tasks", activeKey: activeKey)
                Spacer().frame(width: 4)
                slot(key: "me", icon: "person.crop.circle", label: L.t("tab.me", lang: store.lang), route: "/proto/me", activeKey: activeKey)
            }
            .padding(.horizontal, 15)
            .frame(height: 56)

            Button { store.push("/proto/chat/pick") } label: {
                refImage("eee_fab")
                    .resizable()
                    .scaledToFit()
                    .frame(width: 88, height: 88)
                    .contentShape(Rectangle())
            }
            .accessibilityLabel(isEn ? "AI advisor" : "AI 顧問選擇")
            .zIndex(2)
        }
        .frame(height: 88, alignment: .bottom)
    }
}

struct AaPrimaryButton: View {
    let title: String
    var icon: String? = nil
    var isEnabled: Bool = true
    var action: () -> Void

    var body: some View {
        Button(action: { if isEnabled { action() } }) {
            HStack(spacing: 6) {
                if let icon = icon {
                    Image(systemName: icon).font(.system(size: 16, weight: .semibold))
                }
                Text(title).refFont(.s16, .bold).lineLimit(1)
            }
            .foregroundColor(RefColor.white)
            .frame(maxWidth: .infinity)
            .frame(height: 48)
            .background(RefColor.ctaGradient)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.pill, style: .continuous))
            .opacity(isEnabled ? 1 : 0.5)
        }
        .disabled(!isEnabled)
    }
}

struct DetailFooter<Content: View>: View {
    @ViewBuilder let content: Content

    var body: some View {
        HStack(spacing: 10) {
            content
        }
        .padding(.horizontal, RefSpace.s16)
        .padding(.top, 10)
        .padding(.bottom, 10)
        .background(RefColor.card.ignoresSafeArea(edges: .bottom))
    }
}

struct PillChip: View {
    let title: String
    let selected: Bool
    var selectedBg: Color? = nil
    var selectedInk: Color? = nil
    var selectedBorder: Color? = nil
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Text(title)
                .refFont(.s13, selected ? .semibold : .medium)
                .foregroundColor(selected ? (selectedInk ?? RefColor.chipSelectedText) : RefColor.ink)
                .padding(.horizontal, 12)
                .frame(minHeight: 34)
                .background(selected ? (selectedBg ?? RefColor.chipSelectedBg) : RefColor.chipPlainBg)
                .clipShape(Capsule())
                .overlay(Capsule().stroke(selected ? (selectedBorder ?? RefColor.chipSelectedBorder) : RefColor.chipPlainBorder, lineWidth: 1))
        }
        .buttonStyle(.plain)
    }

}

struct SegmentedTabs: View {
    let options: [(id: String, label: String)]
    @Binding var selected: String
    var trackBg: Color = RefColor.card

    var body: some View {
        HStack(spacing: 0) {
            ForEach(options, id: \.id) { opt in
                Button {
                    withAnimation(.easeInOut(duration: 0.15)) { selected = opt.id }
                } label: {
                    Text(opt.label)
                        .refFont(.s14, selected == opt.id ? .semibold : .medium)
                        .foregroundColor(selected == opt.id ? RefColor.pickedInk : RefColor.inkSecondary)
                        .lineLimit(1)
                        .frame(maxWidth: .infinity)
                        .frame(height: 32)
                        .background(
                            RoundedRectangle(cornerRadius: 16, style: .continuous)
                                .fill(selected == opt.id ? RefColor.selectedPillPeach : Color.clear)
                        )
                        .padding(.vertical, 8)
                        .padding(.horizontal, 4)
                }
                .buttonStyle(.plain)
            }
        }
        .frame(height: 48)
        .background(trackBg)
        .clipShape(RoundedRectangle(cornerRadius: 24, style: .continuous))
    }
}

struct InfoCard<Content: View>: View {
    var title: String? = nil
    var radius: CGFloat = RefRadius.card
    var padding: CGFloat = 14
    @ViewBuilder let content: Content

    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            if let title = title {
                Text(title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
            }
            content
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(padding)
        .background(RefColor.card)
        .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
        .overlay(RoundedRectangle(cornerRadius: radius, style: .continuous).stroke(RefColor.hairlineCool, lineWidth: 1))
    }
}

struct DashedLine: View {
    var color: Color = RefColor.dashedSoftPink

    var body: some View {
        GeometryReader { geo in
            Path { p in
                p.move(to: CGPoint(x: 0, y: 0.5))
                p.addLine(to: CGPoint(x: geo.size.width, y: 0.5))
            }
            .stroke(style: StrokeStyle(lineWidth: 1, dash: [4, 3]))
            .foregroundColor(color)
        }
        .frame(height: 1)
    }
}

struct KeyValueRow: View {
    let key: String
    let value: String
    var valueColor: Color = RefColor.ink

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            Text(key).refFont(.s14).foregroundColor(RefColor.inkSecondary)
            Spacer(minLength: 12)
            Text(value).refFont(.s14, .medium).foregroundColor(valueColor).multilineTextAlignment(.trailing)
        }
        .padding(.vertical, 4)
    }
}

struct StatusPill: View {
    let text: String
    let bg: Color
    let ink: Color

    var body: some View {
        Text(text)
            .refFont(.s12, .semibold)
            .foregroundColor(ink)
            .padding(.horizontal, 10)
            .padding(.vertical, 4)
            .background(bg)
            .clipShape(Capsule())
    }
}

struct SectionHeaderRow: View {
    let title: String
    var actionLabel: String? = nil
    var action: (() -> Void)? = nil

    var body: some View {
        HStack {
            Text(title).refFont(.s20, .semibold).foregroundColor(RefColor.ink)
            Spacer()
            if let actionLabel = actionLabel, let action = action {
                Button(action: action) {
                    Text(actionLabel).refFont(.s13, .medium).foregroundColor(RefColor.accentText)
                }
            }
        }
    }
}

struct InitialDisc: View {
    let text: String
    var size: CGFloat = 44
    var bg: Color = RefColor.peachActionBg
    var ink: Color = RefColor.accentText

    var body: some View {
        ZStack {
            Circle().fill(bg).frame(width: size, height: size)
            Text(String(text.prefix(1)))
                .refFont(size >= 52 ? .s22 : (size >= 40 ? .s18 : .s14), .bold)
                .foregroundColor(ink)
        }
    }
}

struct EmptyStateCard: View {
    let title: String
    let subtitle: String
    var buttonLabel: String? = nil
    var onButton: (() -> Void)? = nil

    var body: some View {
        VStack(spacing: 12) {
            refImage("eee_fab").resizable().scaledToFit().frame(width: 72, height: 72)
            Text(title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).multilineTextAlignment(.center)
            Text(subtitle).refFont(.s13).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center)
            if let buttonLabel = buttonLabel, let onButton = onButton {
                Button(action: onButton) {
                    Text(buttonLabel).refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 20).padding(.vertical, 10)
                        .background(RefColor.peachActionBg).clipShape(Capsule())
                }
            }
        }
        .frame(maxWidth: .infinity)
        .padding(24)
        .cardStyle(radius: RefRadius.card)
    }
}

struct SheetPanel<Content: View>: View {
    @Environment(\.dismiss) private var dismiss
    let title: String
    @ViewBuilder let content: Content

    var body: some View {
        VStack(spacing: 0) {
            HStack {
                Text(title).refFont(.s18, .semibold).foregroundColor(RefColor.ink).lineLimit(1)
                Spacer()
                Button { dismiss() } label: {
                    Text("關閉").refFont(.s14, .medium).foregroundColor(RefColor.accentText)
                }
            }
            .padding(.horizontal, 20)
            .padding(.top, 18)
            .padding(.bottom, 8)
            ScrollView {
                VStack(alignment: .leading, spacing: 12) {
                    content
                }
                .padding(.horizontal, 20)
                .padding(.top, 4)
                .padding(.bottom, 32)
            }
        }
        .background(RefColor.card)
        .presentationBackground(RefColor.card)
        .presentationDetents([.medium, .large])
        .presentationDragIndicator(.visible)
        .presentationCornerRadius(24)
    }
}

struct FlowChips: View {
    let titles: [String]
    let selected: String
    let onSelect: (String) -> Void

    var body: some View {
        // Flexible row wrapping via simple flow layout (iOS 16 Layout)
        FlowLayout(spacing: 8) {
            ForEach(titles, id: \.self) { t in
                PillChip(title: t, selected: selected == t) { onSelect(t) }
            }
        }
    }
}

struct FlowLayout: Layout {
    var spacing: CGFloat = 8

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let maxWidth = proposal.width ?? 360
        var x: CGFloat = 0
        var y: CGFloat = 0
        var rowHeight: CGFloat = 0
        for subview in subviews {
            let size = subview.sizeThatFits(.unspecified)
            if x + size.width > maxWidth && x > 0 {
                x = 0
                y += rowHeight + spacing
                rowHeight = 0
            }
            x += size.width + spacing
            rowHeight = max(rowHeight, size.height)
        }
        return CGSize(width: maxWidth, height: y + rowHeight)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var x = bounds.minX
        var y = bounds.minY
        var rowHeight: CGFloat = 0
        for subview in subviews {
            let size = subview.sizeThatFits(.unspecified)
            if x + size.width > bounds.maxX && x > bounds.minX {
                x = bounds.minX
                y += rowHeight + spacing
                rowHeight = 0
            }
            subview.place(at: CGPoint(x: x, y: y), anchor: .topLeading, proposal: ProposedViewSize(size))
            x += size.width + spacing
            rowHeight = max(rowHeight, size.height)
        }
    }
}
