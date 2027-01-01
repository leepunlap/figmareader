import SwiftUI

struct WishesView: View {
    @EnvironmentObject var store: AppStore
    enum WTab: String { case overview, board, form, thanks }
    @State private var tab: WTab
    @State private var kindFilter: String = "all"
    @State private var sortChoice: String = "top"
    @State private var buildingHiddenDemo: Bool = false
    @State private var onlyThisMonthBoard: Bool = true

    init(route: RouteItem) {
        switch route.params["tab"] {
        case "board": _tab = State(initialValue: .board)
        case "form": _tab = State(initialValue: .form)
        default: _tab = State(initialValue: .overview)
        }
    }

    private var monthWishes: [WishesItem] {
        store.wishes.filter { w in
            if w.status == "building" && buildingHiddenDemo { return false }
            return w.isThisMonth
        }
    }

    private func countFor(_ status: String) -> Int {
        monthWishes.filter { $0.status == status }.count
    }

    private var orderedBoardWishes: [WishesItem] {
        let items = store.wishes.map { WishLogicItem(id: $0.id, kind: $0.kind, votes: $0.votes, isThisMonth: $0.isThisMonth) }
        let ids = filteredSortedWishIds(items: items, kindFilter: kindFilter, sort: sortChoice, onlyThisMonth: onlyThisMonthBoard, frozenOrder: store.frozenOrder)
        let map = Dictionary(uniqueKeysWithValues: store.wishes.map { ($0.id, $0) })
        return ids.compactMap { map[$0] }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: L.t("wishes.title", lang: store.lang))
            if tab != .thanks {
                SegmentedTabs(options: [("overview", "概覽"), ("board", "意見板"), ("form", "提意見")],
                              selected: Binding(get: { tab == .board ? "board" : (tab == .form ? "form" : "overview") }, set: { v in
                                  tab = (v == "board" ? .board : (v == "form" ? .form : .overview))
                              }))
                .padding(.horizontal, 16).padding(.vertical, 6)
                .background(RefColor.pageBgWarm)
            }

            ScrollView {
                Group {
                    switch tab {
                    case .overview: overviewContent
                    case .board: boardContent
                    case .form: formContent
                    case .thanks: thanksContent
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBgWarm)
    }

    private var overviewContent: some View {
        VStack(alignment: .leading, spacing: 14) {
            HStack(spacing: 16) {
                VStack(alignment: .leading, spacing: 6) {
                    StatusPill(text: "2027年1月・本月", bg: RefColor.chipSelectedBg, ink: RefColor.pickedInk)
                    Text("大家嘅想法\n我哋逐個睇").refFont(.s20, .bold).foregroundColor(RefColor.ink).lineSpacing(2)
                    Text("投票一齊排優次，撳下面睇詳情").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
                Spacer(minLength: 0)
                refImage("wishes_hero").resizable().scaledToFit().frame(width: 108, height: 72)
            }
            .padding(14)
            .background(RefColor.pageBgWarm)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.card, style: .continuous))

            InfoCard {
                HStack(spacing: 18) {
                    WishesDonut(counts: [
                        ("collecting", countFor("collecting")),
                        ("planned", countFor("planned")),
                        ("building", buildingHiddenDemo ? 0 : countFor("building")),
                        ("live", countFor("live"))
                    ], total: monthWishes.count)
                    VStack(alignment: .leading, spacing: 10) {
                        ForEach(["collecting", "planned", "building", "live"], id: \.self) { st in
                            let count = st == "building" && buildingHiddenDemo ? 0 : countFor(st)
                            if st != "building" || count > 0 {
                                let look = statusLook(st)
                                HStack(spacing: 8) {
                                    Circle().fill(look.ring).frame(width: 10, height: 10)
                                    Text(look.label).refFont(.s14, .medium).foregroundColor(look.ink)
                                    Spacer()
                                    Text("\(count)").refFont(.s16, .bold).foregroundColor(RefColor.ink)
                                }
                            }
                        }
                    }
                    .frame(maxWidth: .infinity)
                }
                Divider()
                Toggle("預覽：決定做為 0 時隱藏藍色段", isOn: $buildingHiddenDemo).refFont(.s12).tint(RefColor.ctaStart)
            }

            HStack(spacing: 12) {
                AaPrimaryButton(title: "睇意見板投票 ›") { tab = .board }
            }
            Button { tab = .form } label: {
                Text("＋ 提個新想法").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                    .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
            }
        }
    }

    private var boardContent: some View {
        let ordered = orderedBoardWishes
        let ids = ordered.map { $0.id }
        return VStack(alignment: .leading, spacing: 12) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    PillChip(title: L.t("wishes.all", lang: store.lang), selected: kindFilter == "all") { kindFilter = "all" }
                    PillChip(title: L.t("wishes.newFeature", lang: store.lang), selected: kindFilter == "new_feature") { kindFilter = "new_feature" }
                    PillChip(title: L.t("wishes.change", lang: store.lang), selected: kindFilter == "change") { kindFilter = "change" }
                }
            }
            HStack(spacing: 8) {
                Text("排序：").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                PillChip(title: "最多支持", selected: sortChoice == "top") { sortChoice = "top" }
                PillChip(title: "最新", selected: sortChoice == "latest") { sortChoice = "latest" }
                Spacer()
                PillChip(title: onlyThisMonthBoard ? "本月" : "全部月份", selected: onlyThisMonthBoard) { onlyThisMonthBoard.toggle() }
                if !store.frozenOrder.isEmpty {
                    Text("已凍結排序").refFont(.s11).foregroundColor(RefColor.accentText)
                }
            }
            if store.frozenOrder.isEmpty {
                Text("第一次投票後，列表順序會凍結方便你繼續瀏覽；新提交嘅意見會排最前。")
                    .refFont(.s12).foregroundColor(RefColor.inkSecondary)
            }

            ForEach(ordered, id: \.id) { w in
                let look = statusLook(w.status)
                let voted = store.votedIds.contains(w.id)
                VStack(alignment: .leading, spacing: 10) {
                    HStack(spacing: 8) {
                        StatusPill(text: look.label, bg: look.soft, ink: look.ink)
                        Text(w.kind == "new_feature" ? "新增功能" : "改善現有功能").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        Spacer()
                        if !w.isThisMonth { StatusPill(text: "上月", bg: RefColor.coolChipBg, ink: RefColor.inkSecondary) }
                    }
                    Text(w.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                    Text(w.detail).refFont(.s14).foregroundColor(RefColor.inkSecondary).lineSpacing(3)
                    if !w.eta.isEmpty {
                        HStack(spacing: 4) {
                            Image(systemName: "clock").font(.system(size: 12)).foregroundColor(RefColor.accentText)
                            Text(w.eta).refFont(.s12, .medium).foregroundColor(RefColor.accentText)
                        }
                    }
                    HStack {
                        Text("作者：\(w.isThisMonth ? "家長" : "示範用戶")").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        Spacer()
                        Button {
                            store.voteWish(w.id, visibleOrderedIds: ids)
                        } label: {
                            VStack(spacing: 2) {
                                Text(voted ? "✓ 已支持" : "＋ 支持").refFont(.s12, .semibold)
                                Text("\(w.votes)").refFont(.s14, .bold)
                            }
                            .foregroundColor(voted ? RefColor.chipSelectedText : RefColor.accentText)
                            .frame(width: 90, height: 52)
                            .background(voted ? RefColor.chipSelectedBg : RefColor.peachSoft)
                            .clipShape(RoundedRectangle(cornerRadius: 16, style: .continuous))
                            .overlay(RoundedRectangle(cornerRadius: 16, style: .continuous).stroke(voted ? RefColor.chipSelectedBorder : RefColor.hairline, lineWidth: 1))
                        }
                        .buttonStyle(.plain)
                    }
                }
                .padding(14)
                .background(RefColor.card)
                .clipShape(RoundedRectangle(cornerRadius: 20, style: .continuous))
                .overlay(RoundedRectangle(cornerRadius: 20, style: .continuous).stroke(RefColor.hairlineCool, lineWidth: 1))
            }

            Button { tab = .form } label: {
                Text("＋ 提一個意見").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                    .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
            }
        }
    }

    private var formContent: some View {
        VStack(alignment: .leading, spacing: 14) {
            InfoCard(title: "提意見") {
                Text("意見類型").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                HStack(spacing: 8) {
                    PillChip(title: L.t("wishes.formNew", lang: store.lang), selected: store.wishDraftKind == "new_feature") { store.wishDraftKind = "new_feature" }
                    PillChip(title: L.t("wishes.formChange", lang: store.lang), selected: store.wishDraftKind == "change") { store.wishDraftKind = "change" }
                }
                Text("標題（\(store.wishDraftTitle.trimmingCharacters(in: .whitespacesAndNewlines).count) 字）").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                TextField("簡單講低你想要嘅改變（最少 2 個字）", text: $store.wishDraftTitle)
                    .refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                if !store.wishDraftTitle.isEmpty && !store.canSubmitWish {
                    Text("標題至少需要 2 個字先可以提交").refFont(.s12).foregroundColor(RefColor.danger)
                }
                Text("詳情補充（可選）").refFont(.s14, .medium).foregroundColor(RefColor.ink)
                TextField("多講兩句你嘅使用場景，等大家更容易明白", text: $store.wishDraftDetail, axis: .vertical)
                    .lineLimit(3...6).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                Toggle("匿名提交", isOn: $store.wishDraftAnonymous).refFont(.s14, .medium).tint(RefColor.ctaStart)
                Text(store.wishDraftAnonymous ? "會以「匿名家長」顯示你嘅身份" : "會以「\(store.userName)」名義顯示").refFont(.s12).foregroundColor(RefColor.inkSecondary)

                HStack(alignment: .top, spacing: 8) {
                    Image(systemName: "lock.shield").font(.system(size: 16)).foregroundColor(RefColor.accentText)
                    Text("私隱提示：請唔好喺意見入面填電話號碼、住址、身份證號碼等個人資料。")
                        .refFont(.s12).foregroundColor(RefColor.inkSecondary).lineSpacing(3)
                }
                .padding(12).background(RefColor.privacyBoxBg).clipShape(RoundedRectangle(cornerRadius: 16))
            }

            InfoCard(title: "示範提交結果（測試 Thanks 三種狀態）") {
                HStack(spacing: 8) {
                    ForEach(["added", "merged", "held"], id: \.self) { o in
                        PillChip(title: o, selected: store.wishDemoOutcome == o) { store.wishDemoOutcome = o }
                    }
                }
            }

            AaPrimaryButton(title: "提交意見 →", isEnabled: store.canSubmitWish) {
                if store.submitWish() != nil {
                    tab = .thanks
                }
            }
            Button { tab = .board } label: {
                Text("睇吓大家嘅意見 ›").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                    .frame(maxWidth: .infinity).padding(.vertical, 8)
            }
        }
    }

    private var thanksContent: some View {
        let outcome = store.sentWishOutcome ?? store.wishDemoOutcome
        let cfg: (String, String, String, Color, Color) = {
            switch outcome {
            case "merged":
                return ("已合併到相近意見", "我哋將你嘅想法同現有意見合埋一齊，支持票已加落主意見，大家一齊推動佢！", "person.3.sequence.fill", RefColor.buildingSoft, RefColor.buildingInk)
            case "held":
                return ("已收到，整理緊", "你嘅意見暫時放喺整理區，核實內容之後就會公開到意見板。", "tray.and.arrow.down.fill", RefColor.plannedSoft, RefColor.plannedInk)
            default:
                return ("多謝你嘅意見！", "已加入意見板，大家而家可以一齊支持你嘅想法。", "checkmark.circle.fill", RefColor.successSoft, RefColor.successInk)
            }
        }()
        return VStack(alignment: .leading, spacing: 16) {
            VStack(spacing: 12) {
                ZStack {
                    Circle().fill(cfg.3).frame(width: 76, height: 76)
                    Image(systemName: cfg.2).font(.system(size: 32)).foregroundColor(cfg.4)
                }
                Text(cfg.0).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                Text(cfg.1).refFont(.s14).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center).lineSpacing(4)
                if !store.lastSubmittedWishTitle.isEmpty {
                    Text("「\(store.lastSubmittedWishTitle)」").refFont(.s16, .semibold).foregroundColor(RefColor.accentText).multilineTextAlignment(.center)
                }
                StatusPill(text: "結果版本：\(outcome)", bg: cfg.3, ink: cfg.4)
            }
            .padding(24)
            .frame(maxWidth: .infinity)
            .cardStyle(radius: RefRadius.group)

            InfoCard(title: "切換預覽 Thanks 結果版本") {
                HStack(spacing: 8) {
                    ForEach(["added", "merged", "held"], id: \.self) { o in
                        PillChip(title: o, selected: outcome == o) { store.sentWishOutcome = o }
                    }
                }
            }

            AaPrimaryButton(title: "睇吓大家嘅意見 ›") { tab = .board }
            Button {
                store.resetWishForAnother()
                tab = .form
            } label: {
                Text("再提一個意見").refFont(.s16, .semibold).foregroundColor(RefColor.accentText)
                    .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.peachActionBg).clipShape(Capsule())
            }
        }
    }
}

struct WishesDonut: View {
    let counts: [(String, Int)]
    let total: Int

    var body: some View {
        ZStack {
            Circle().stroke(RefColor.coolChipBg, lineWidth: 16).frame(width: 118, height: 118)
            ForEach(Array(donutSegments().enumerated()), id: \.offset) { _, seg in
                Circle()
                    .trim(from: seg.1, to: max(seg.1, seg.2))
                    .stroke(statusLook(seg.0).ring, style: StrokeStyle(lineWidth: 16, lineCap: .butt))
                    .frame(width: 118, height: 118)
                    .rotationEffect(.degrees(-90))
            }
            VStack(spacing: 0) {
                Text("\(total)").refFont(.s28, .bold).foregroundColor(RefColor.ink)
                Text("本月意見").refFont(.s11).foregroundColor(RefColor.inkSecondary)
            }
        }
        .frame(width: 136, height: 136)
    }

    private func donutSegments() -> [(String, CGFloat, CGFloat)] {
        guard total > 0 else { return [] }
        let radius = 59.0
        let circumference = 2 * Double.pi * radius
        let gap = 4.0 / circumference
        let active = counts.filter { $0.1 > 0 }
        var cursor = 0.0
        var computed: [(String, CGFloat, CGFloat)] = []
        for (idx, item) in active.enumerated() {
            let span = Double(item.1) / Double(total)
            let halfGap = active.count > 1 ? gap / 2 : 0
            let segStart = cursor + (idx == 0 ? 0 : halfGap)
            let segEnd = cursor + span - (idx == active.count - 1 ? 0 : halfGap)
            computed.append((item.0, CGFloat(segStart), CGFloat(max(segStart, segEnd))))
            cursor += span
        }
        return computed
    }
}
