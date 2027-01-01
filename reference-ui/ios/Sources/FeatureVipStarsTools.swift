import SwiftUI

struct VIPView: View {
    @EnvironmentObject var store: AppStore
    @State private var tier: String
    @State private var billing: String
    @State private var showPaySheet = false
    @State private var activatedTierLabel: String = ""

    init(route: RouteItem) {
        let t = (route.params["tier"] ?? "vip").lowercased()
        _tier = State(initialValue: ["vip", "svip", "ssvip"].contains(t) ? t : "vip")
        _billing = State(initialValue: route.params["billing"] == "monthly" ? "monthly" : "yearly")
    }

    private var plan: MembershipplansItem {
        FakeData.membershipPlans.first(where: { $0.tier == tier && $0.billing == billing })
            ?? FakeData.membershipPlans[0]
    }

    private var tierName: String {
        switch tier { case "vip": return "VIP"; case "svip": return "SVIP"; default: return "SSVIP" }
    }

    private var planQuota: String {
        FakeData.membershipPlans.first(where: { $0.tier == tier })?.dailyAiQuotaLabel ?? plan.dailyAiQuotaLabel
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "會員計劃")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    VStack(alignment: .leading, spacing: 8) {
                        Text("選擇適合你家庭嘅會員計劃").refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        Text("更多 AI 顧問問答與專屬親子禮遇（本地示範）").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                    }

                    SegmentedTabs(options: [("vip", "VIP"), ("svip", "SVIP"), ("ssvip", "SSVIP")], selected: $tier)

                    HStack(spacing: 10) {
                        ForEach([("monthly", "月費", "按月彈性訂閱"), ("yearly", "年費", "最抵年均優惠")], id: \.0) { b, title, sub in
                            Button { billing = b } label: {
                                VStack(alignment: .leading, spacing: 4) {
                                    HStack {
                                        Text(title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                        Spacer()
                                        if billing == b {
                                            Image(systemName: "checkmark.circle.fill").font(.system(size: 16)).foregroundColor(RefColor.ctaStart)
                                        }
                                    }
                                    Text(sub).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                .padding(12)
                                .frame(maxWidth: .infinity, alignment: .leading)
                                .background(billing == b ? RefColor.chipSelectedBg : RefColor.card)
                                .clipShape(RoundedRectangle(cornerRadius: RefRadius.inner, style: .continuous))
                                .overlay(RoundedRectangle(cornerRadius: RefRadius.inner).stroke(billing == b ? RefColor.chipSelectedBorder : RefColor.hairlineCool, lineWidth: 1))
                            }
                            .buttonStyle(.plain)
                        }
                    }

                    if plan.hasBonusGiftStrip {
                        HStack(spacing: 8) {
                            Image(systemName: "gift.fill").font(.system(size: 16)).foregroundColor(RefColor.accentText)
                            Text("限時贈送：加送親子禮品包（示範條件：hasBonusGiftStrip = true）").refFont(.s12, .semibold).foregroundColor(RefColor.accentText).lineLimit(2)
                            Spacer()
                        }
                        .padding(12).background(RefColor.peachActionBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                    }

                    VStack(alignment: .leading, spacing: 10) {
                        HStack {
                            Text("\(plan.tierLabel)・\(plan.billing == "yearly" ? "年費計劃" : "月費計劃")").refFont(.s18, .bold).foregroundColor(RefColor.ink)
                            Spacer()
                            refImage("vip_art").resizable().scaledToFit().frame(width: 64, height: 46)
                        }
                        HStack(alignment: .lastTextBaseline, spacing: 8) {
                            Text("HK$\(plan.priceHkd)").refFont(.s34, .bold).foregroundColor(RefColor.accentText)
                            Text("/\(plan.billing == "yearly" ? "年" : "月")").refFont(.s16).foregroundColor(RefColor.inkSecondary)
                            Text("HK$\(plan.originalPriceHkd)").refFont(.s14).strikethrough().foregroundColor(RefColor.tabInactive)
                        }
                        HStack(spacing: 8) {
                            StatusPill(text: "折合每月 HK$\(plan.monthlyEquivHkd)", bg: RefColor.peachSoft, ink: RefColor.peachActionText)
                        }
                        Text("每日 AI 提問次數：\(plan.dailyAiQuotaLabel)").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                    }
                    .padding(16).cardStyle(radius: RefRadius.group)

                    HStack(spacing: 10) {
                        InfoCard(title: "AI 顧問同行") {
                            Text("每日 \(planQuota) 次 AI 提問配額，4 位專科顧問任你揀。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                        InfoCard(title: "家庭專屬禮遇") {
                            Text("會員活動優先報名與獨家育兒資源（示範）。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        }
                    }

                    InfoCard(title: "會員權益比較") {
                        comparisonRow("權益項目", "免費版", "\(plan.tierLabel)方案", header: true)
                        DashedLine(color: RefColor.hairlineCool)
                        comparisonRow("AI 提問次數", "有限次數", plan.dailyAiQuotaLabel)
                        DashedLine(color: RefColor.hairlineCool)
                        comparisonRow("專家顧問", "基本顧問", "全部 4 位顧問")
                        DashedLine(color: RefColor.hairlineCool)
                        comparisonRow("任務包解鎖", "部分", "全部 7 天進階")
                        DashedLine(color: RefColor.hairlineCool)
                        comparisonRow("活動優先報名", "—", billing == "yearly" ? "全年優先＋贈禮" : "每月優先")
                    }

                    if !activatedTierLabel.isEmpty {
                        HStack(spacing: 10) {
                            Image(systemName: "checkmark.seal.fill").font(.system(size: 22)).foregroundColor(RefColor.liveInk)
                            VStack(alignment: .leading, spacing: 4) {
                                Text("已開通 \(activatedTierLabel)（示範）").refFont(.s16, .semibold).foregroundColor(RefColor.successInk)
                                Text("而家你嘅會員層級已即時更新到 Me 同 AI 配額設定。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                            }
                            Spacer()
                        }
                        .padding(14).background(RefColor.successSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                        Button { store.push("/proto/me") } label: {
                            Text("去 Me 查看會員權益 ›").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity, alignment: .center)
                        }
                    }
                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)

            HStack {
                VStack(alignment: .leading, spacing: 2) {
                    Text("\(tierName)・\(billing == "yearly" ? "年費" : "月費")").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    Text("HK$\(plan.priceHkd)").refFont(.s22, .bold).foregroundColor(RefColor.accentText)
                }
                Spacer()
                AaPrimaryButton(title: "立即開通 · HK$\(plan.priceHkd)") { showPaySheet = true }.frame(maxWidth: 230)
            }
            .padding(.horizontal, 16).padding(.vertical, 10)
            .background(RefColor.card)
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showPaySheet) {
            SheetPanel(title: "模擬開通會員") {
                VStack(spacing: 12) {
                    Image(systemName: "checkmark.shield.fill").font(.system(size: 32)).foregroundColor(RefColor.accentText)
                    Text("模擬開通，不會扣款").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                    Text("你揀咗 \(plan.tierLabel)（\(plan.billing == "yearly" ? "年費" : "月費")）HK$\(plan.priceHkd)。確認後會將 store 入面嘅 userTier 更新為「\(plan.tier)」，方便測試 AI 配額彈窗。")
                        .refFont(.s14).foregroundColor(RefColor.inkSecondary).multilineTextAlignment(.center)
                    AaPrimaryButton(title: "確認模擬開通") {
                        store.userTier = plan.tier
                        activatedTierLabel = plan.tierLabel
                        showPaySheet = false
                        store.showToast("已開通 \(plan.tierLabel)（示範）")
                    }
                }
                .frame(maxWidth: .infinity)
            }
        }
    }

    private func comparisonRow(_ a: String, _ b: String, _ c: String, header: Bool = false) -> some View {
        HStack {
            Text(a).refFont(.s13, header ? .semibold : .medium).foregroundColor(header ? RefColor.inkSecondary : RefColor.ink).frame(maxWidth: .infinity, alignment: .leading)
            Text(b).refFont(.s13).foregroundColor(RefColor.inkSecondary).frame(width: 76, alignment: .center)
            Text(c).refFont(.s13, .semibold).foregroundColor(RefColor.accentText).frame(width: 96, alignment: .center)
        }
        .padding(.vertical, 6)
    }
}

struct StarsView: View {
    @EnvironmentObject var store: AppStore

    private let cols = [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)]

    var body: some View {
        VStack(spacing: 0) {
            HStack {
                Button { store.back() } label: {
                    Image(systemName: "chevron.left").font(.system(size: 20, weight: .semibold)).foregroundColor(RefColor.ink)
                        .frame(width: 36, height: 40)
                }
                Text("米星").refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                Spacer()
                Button { store.push("/proto/stars/records") } label: {
                    Text("米星明細 ›").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        .padding(.horizontal, 12).padding(.vertical, 7).background(RefColor.card).clipShape(Capsule())
                }
            }
            .padding(.horizontal, 12).frame(height: 52).background(RefColor.pageBg)

            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    ZStack {
                        RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous)
                            .fill(RefColor.heroGradient).frame(minHeight: 136)
                        VStack(spacing: 8) {
                            Text("米星餘額").refFont(.s14, .semibold).foregroundColor(RefColor.white)
                            if store.starBalanceNull {
                                Text("未開始").refFont(.s28, .bold).foregroundColor(RefColor.white)
                            } else {
                                Text("\(store.starBalance)").refFont(.s34, .bold).foregroundColor(RefColor.white)
                            }
                            Button { store.checkInStars() } label: {
                                Text(store.checkedInToday ? "今日已簽到 ✓" : "簽到領米星 +10")
                                    .refFont(.s13, .bold).foregroundColor(store.checkedInToday ? RefColor.inkSecondary : RefColor.accentText)
                                    .padding(.horizontal, 18).frame(height: 36).background(RefColor.white).clipShape(Capsule())
                            }
                            .disabled(store.checkedInToday)
                        }
                        .padding(16)
                    }

                    Toggle("模擬未開通(null)餘額", isOn: $store.starBalanceNull).refFont(.s12).tint(RefColor.ctaStart).padding(.horizontal, 4)

                    SectionHeaderRow(title: "米星精選", actionLabel: "進入米星商城 ›") { store.push("/proto/stars/shop") }

                    LazyVGrid(columns: cols, spacing: 12) {
                        ForEach(Array(FakeData.starProducts.prefix(6)), id: \.id) { p in
                            Button { store.push("/proto/stars/shop/\(p.id)") } label: {
                                VStack(alignment: .leading, spacing: 6) {
                                    ZStack {
                                        RoundedRectangle(cornerRadius: 12).fill(RefColor.peachSoft).frame(height: 58)
                                        Image(systemName: "gift.fill").font(.system(size: 24)).foregroundColor(RefColor.brandOrange)
                                    }
                                    Text(p.title).refFont(.s12, .semibold).foregroundColor(RefColor.ink).lineLimit(2).fixedSize(horizontal: false, vertical: true)
                                    Text("\(p.costStars) 米星").refFont(.s13, .bold).foregroundColor(RefColor.accentText).lineLimit(1)
                                }
                                .padding(10).cardStyle(radius: RefRadius.card)
                            }
                            .buttonStyle(.plain)
                        }
                    }

                }
                .padding(16)
            }
            .scrollBounceBehavior(.basedOnSize)
        }
        .background(RefColor.pageBg)
    }
}

struct StarRecordsView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "米星明細")
            ScrollView {
                VStack(spacing: 10) {
                    InfoCard {
                        KeyValueRow(key: "目前餘額", value: "\(store.starBalance) 米星", valueColor: RefColor.accentText)
                    }
                    ForEach(Array(store.starLedger.enumerated()), id: \.offset) { _, item in
                        InfoCard {
                            HStack {
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(item.title).refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                    Text(item.dateLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                Text(item.delta > 0 ? "+\(item.delta)" : "\(item.delta)").refFont(.s18, .bold).foregroundColor(item.delta > 0 ? RefColor.liveInk : RefColor.inkSecondary)
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct StarShopView: View {
    @EnvironmentObject var store: AppStore
    @State private var filter = "全部"

    private var items: [StarproductsItem] {
        if filter == "可用" { return FakeData.starProducts.filter { $0.stockStatus == "available" } }
        if filter == "狀態示範" { return FakeData.starProducts.filter { $0.stockStatus != "available" } }
        return FakeData.starProducts
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "米星商城")
            HStack(spacing: 8) {
                ForEach(["全部", "可用", "狀態示範"], id: \.self) { f in PillChip(title: f, selected: filter == f) { filter = f } }
                Spacer()
                Text("\(store.starBalance) 米星").refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
            }
            .padding(16)
            ScrollView {
                LazyVGrid(columns: [GridItem(.flexible(), spacing: 12), GridItem(.flexible(), spacing: 12)], spacing: 12) {
                    ForEach(items, id: \.id) { p in
                        Button { store.push("/proto/stars/shop/\(p.id)") } label: {
                            VStack(alignment: .leading, spacing: 8) {
                                Text(p.tag).refFont(.s11).foregroundColor(RefColor.accentText)
                                Text(p.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink).lineLimit(2)
                                Text("\(p.costStars) 米星").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
                            }
                            .padding(14).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.card)
                        }.buttonStyle(.plain)
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct StarProductDetailView: View {
    @EnvironmentObject var store: AppStore
    let product: StarproductsItem
    @State private var status: String
    @State private var showConfirm = false
    @State private var redeemed = false

    init(productId: String) {
        let p = FakeData.starProducts.first(where: { $0.id == productId }) ?? FakeData.starProducts[0]
        product = p
        _status = State(initialValue: p.stockStatus)
    }

    private var statusReason: String {
        switch status {
        case "available": return "庫存充足，可以兌換"
        case "delisted": return "商品已下架"
        case "limit-reached": return "已達每月兌換上限"
        case "insufficient-stars": return "米星不足（目前 \(store.starBalance) 米星，需要 \(product.costStars) 米星）"
        default: return "已售罄（out-of-stock）"
        }
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "商品詳情")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    InfoCard(title: "狀態預覽（檢視同一模板嘅 5 種庫存狀態）") {
                        FlowLayout(spacing: 8) {
                            ForEach(["available", "delisted", "limit-reached", "insufficient-stars", "out-of-stock"], id: \.self) { st in
                                PillChip(title: st, selected: status == st) { status = st; redeemed = false }
                            }
                        }
                    }
                    InfoCard {
                        ZStack {
                            RoundedRectangle(cornerRadius: 16).fill(RefColor.peachSoft).frame(height: 140)
                            Image(systemName: "gift.fill").font(.system(size: 34)).foregroundColor(RefColor.brandOrange)
                        }
                        Text(product.tag).refFont(.s12, .semibold).foregroundColor(RefColor.accentText)
                        Text(product.title).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                        KeyValueRow(key: "所需米星", value: "\(product.costStars) 米星", valueColor: RefColor.accentText)
                        KeyValueRow(key: "目前餘額", value: "\(store.starBalance) 米星")
                        Text("狀態說明：\(statusReason)").refFont(.s13, .medium).foregroundColor(status == "available" ? RefColor.liveInk : RefColor.danger)
                    }
                    if redeemed {
                        InfoCard(title: "兌換成功！") {
                            Text("已扣減 \(product.costStars) 米星，新餘額為 \(store.starBalance) 米星，明細已記入帳本。").refFont(.s14).foregroundColor(RefColor.successInk)
                            Button { store.push("/proto/stars/records") } label: {
                                Text("查看米星明細 ›").refFont(.s13, .semibold).foregroundColor(RefColor.accentText)
                            }
                        }
                    } else if status == "available" {
                        AaPrimaryButton(title: "立即兌換") { showConfirm = true }
                    } else {
                        Text("暫時無法兌換").refFont(.s16, .bold).foregroundColor(RefColor.inkSecondary)
                            .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.coolChipBg).clipShape(Capsule())
                    }
                    HStack(spacing: 12) {
                        Button { store.push("/proto/stars/shop") } label: {
                            Text("返回商城").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).frame(height: 44).cardStyle(radius: RefRadius.pill)
                        }
                        Button { store.push("/proto/stars") } label: {
                            Text("去賺米星").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                                .frame(maxWidth: .infinity).frame(height: 44).cardStyle(radius: RefRadius.pill)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(isPresented: $showConfirm) {
            SheetPanel(title: "確認兌換") {
                Text("確認以 \(product.costStars) 米星兌換「\(product.title)」？").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                Text("目前餘額：\(store.starBalance) 米星").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                if store.starBalance < product.costStars {
                    Text("你嘅米星唔夠，兌換會被取消（米星唔會扣）。").refFont(.s14, .medium).foregroundColor(RefColor.danger)
                }
                AaPrimaryButton(title: "確認兌換") {
                    if store.redeemStarProduct(product) {
                        showConfirm = false
                        redeemed = true
                        store.showToast("兌換成功，已扣減 \(product.costStars) 米星")
                    } else {
                        showConfirm = false
                        status = "insufficient-stars"
                        store.showToast("米星不足，未能兌換")
                    }
                }
            }
        }
    }
}

struct AIToolsHubView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "AI 工具")
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    VStack(alignment: .leading, spacing: 6) {
                        Text("親子理財與習慣工具").refFont(.s22, .bold).foregroundColor(RefColor.white)
                        Text("兩個獨立小工具，幫小朋友建立好習慣（數值互不相通）").refFont(.s12).foregroundColor(RefColor.white)
                    }
                    .padding(18).frame(maxWidth: .infinity, alignment: .leading)
                    .background(RefColor.heroGradient).clipShape(RoundedRectangle(cornerRadius: RefRadius.group))

                    Button { store.push("/proto/ai-tools/rewards") } label: {
                        HStack(spacing: 14) {
                            VStack(alignment: .leading, spacing: 8) {
                                Text("獎勵").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                                Text("小朋友任務星星與禮物兌換").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            }
                            Spacer()
                            refImage("reward_card_art").resizable().scaledToFit().frame(width: 88, height: 88)
                        }
                        .padding(20).background(RefColor.card).clipShape(RoundedRectangle(cornerRadius: 32, style: .continuous))
                        .overlay(RoundedRectangle(cornerRadius: 32).stroke(RefColor.hairlineCool, lineWidth: 1))
                    }
                    .buttonStyle(.plain)

                    Button { store.push("/proto/ai-tools/bank") } label: {
                        HStack(spacing: 14) {
                            VStack(alignment: .leading, spacing: 8) {
                                Text("模擬小銀行").refFont(.s20, .bold).foregroundColor(RefColor.ink)
                                Text("零用錢收入支出記帳本與儲蓄目標").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                            }
                            Spacer()
                            refImage("bank_card_art").resizable().scaledToFit().frame(width: 88, height: 88)
                        }
                        .padding(20).background(RefColor.card).clipShape(RoundedRectangle(cornerRadius: 32, style: .continuous))
                        .overlay(RoundedRectangle(cornerRadius: 32).stroke(RefColor.hairlineCool, lineWidth: 1))
                    }
                    .buttonStyle(.plain)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct RewardsView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedChildId = "c1"
    @State private var section = "tasks"
    @State private var giftToConfirm: RewardgiftsItem?
    @State private var lastExchangedGift: String?
    @State private var showAddTask = false
    @State private var newTaskTitle = ""
    @State private var newTaskStars = 2

    private var childTasks: [RewardtasksItem] {
        store.rewardTasks.filter { $0.childId == selectedChildId }
    }

    private var selectedChildName: String {
        store.children.first(where: { $0.id == selectedChildId })?.name ?? "小朋友"
    }

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "獎勵", rightLabel: "新增") { showAddTask = true }
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(spacing: 8) {
                            ForEach(Array(store.children.prefix(3)), id: \.id) { c in
                                PillChip(title: c.name, selected: selectedChildId == c.id) { selectedChildId = c.id }
                            }
                        }
                    }
                    VStack(alignment: .leading, spacing: 6) {
                        Text("\(selectedChildName) 嘅獎勵星星").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Text("\(store.rewardBalance(for: selectedChildId)) 粒").refFont(.s34, .bold).foregroundColor(RefColor.accentText)
                        Text("星星唔會因未完成任務而扣減，小朋友之間唔比較").refFont(.s13, .medium).foregroundColor(RefColor.accentText)
                    }
                    .padding(18).frame(maxWidth: .infinity, alignment: .leading)
                    .background(RefColor.peachActionBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.group))

                    SegmentedTabs(options: [("tasks", "每日任務"), ("gifts", "禮物兌換")], selected: $section)

                    if section == "tasks" {
                        ForEach(childTasks, id: \.id) { t in
                            InfoCard {
                                HStack(spacing: 12) {
                                    VStack(alignment: .leading, spacing: 4) {
                                        Text(t.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                        Text("完成獎勵：+\(t.stars) 粒星星").refFont(.s12).foregroundColor(RefColor.accentText)
                                    }
                                    Spacer()
                                    if t.done {
                                        StatusPill(text: "已完成 ✓", bg: RefColor.successSoft, ink: RefColor.successInk)
                                    } else {
                                        Button { store.confirmRewardTask(t.id); store.showToast("已確認 \(t.title)，+\(t.stars) 粒星星") } label: {
                                            Text("家長確認").refFont(.s12, .semibold).foregroundColor(RefColor.white)
                                                .padding(.horizontal, 12).frame(height: 34).background(RefColor.ctaGradient).clipShape(Capsule())
                                        }
                                    }
                                }
                            }
                        }
                    } else {
                        if let giftName = lastExchangedGift {
                            HStack(spacing: 8) {
                                Image(systemName: "checkmark.circle.fill").foregroundColor(RefColor.liveInk)
                                Text("已兌換「\(giftName)」・\(selectedChildName) 而家仲有 \(store.rewardBalance(for: selectedChildId)) 粒星星")
                                    .refFont(.s13, .semibold).foregroundColor(RefColor.successInk)
                            }
                            .padding(12).background(RefColor.successSoft).clipShape(RoundedRectangle(cornerRadius: RefRadius.inner))
                        }
                        ForEach(store.rewardGifts, id: \.id) { g in
                            InfoCard {
                                HStack {
                                    VStack(alignment: .leading, spacing: 4) {
                                        Text(g.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                        Text("需要 \(g.costStars) 粒獎勵星星").refFont(.s12).foregroundColor(RefColor.accentText)
                                    }
                                    Spacer()
                                    Button { giftToConfirm = g } label: {
                                        Text("兌換").refFont(.s13, .semibold).foregroundColor(RefColor.white)
                                            .padding(.horizontal, 16).frame(height: 34).background(RefColor.ctaGradient).clipShape(Capsule())
                                    }
                                }
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(item: $giftToConfirm) { g in
            SheetPanel(title: "確認兌換禮物") {
                let bal = store.rewardBalance(for: selectedChildId)
                Text("用 \(g.costStars) 粒獎勵星星換「\(g.title)」？").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                KeyValueRow(key: "\(selectedChildName) 現有星星", value: "\(bal) 粒")
                KeyValueRow(key: "兌換後餘額", value: "\(max(0, bal - g.costStars)) 粒")
                AaPrimaryButton(title: "確認兌換") {
                    if store.exchangeGift(g, childId: selectedChildId) {
                        lastExchangedGift = g.title
                        store.showToast("兌換成功！")
                    } else {
                        store.showToast("星星唔夠，繼續儲啦！")
                    }
                    giftToConfirm = nil
                }
            }
        }
        .sheet(isPresented: $showAddTask) {
            SheetPanel(title: "新增獎勵任務") {
                TextField("任務內容，例如：自己執好書包", text: $newTaskTitle).refFont(.s14).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                HStack {
                    Text("完成獎勵星星：").refFont(.s14)
                    Spacer()
                    Stepper("\(newTaskStars) 粒", value: $newTaskStars, in: 1...20).refFont(.s16, .semibold).frame(maxWidth: 170)
                }
                AaPrimaryButton(title: "新增任務", isEnabled: !newTaskTitle.trimmingCharacters(in: .whitespaces).isEmpty) {
                    store.rewardTasks.append(RewardtasksItem(id: "rt-\(store.rewardTasks.count + 1)", childId: selectedChildId, title: newTaskTitle, stars: newTaskStars, done: false))
                    newTaskTitle = ""
                    showAddTask = false
                }
            }
        }
    }

}
extension RewardgiftsItem: Identifiable {}

struct BankView: View {
    @EnvironmentObject var store: AppStore
    @State private var selectedChildId = "c1"
    @State private var sheetKind: String?
    @State private var amount = 10
    @State private var note = "零用錢"
    @State private var parentConfirmed = false
    @State private var savedBanner = ""

    private let notesIn = ["零用錢", "利是", "做家務獎勵", "生日禮物錢"]
    private let notesOut = ["買文具", "買零食", "買玩具", "捐款"]

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "模擬小銀行")
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    HStack(spacing: 8) {
                        ForEach(["c1", "c2"], id: \.self) { cid in
                            let name = store.children.first(where: { $0.id == cid })?.name ?? cid
                            PillChip(title: name, selected: selectedChildId == cid) { selectedChildId = cid }
                        }
                    }
                    VStack(alignment: .leading, spacing: 6) {
                        Text("小銀行戶口結餘（HK$ 示範）").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                        Text("HK$\(store.bankBalance(for: selectedChildId))").refFont(.s34, .bold).foregroundColor(RefColor.ink)
                        Text("零用錢記帳本（示範），唔涉及真錢交易").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    .padding(18).frame(maxWidth: .infinity, alignment: .leading).cardStyle(radius: RefRadius.group)

                    VStack(alignment: .leading, spacing: 8) {
                        Text("儲蓄目標：買單車").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                        HStack {
                            GeometryReader { geo in
                                ZStack(alignment: .leading) {
                                    Capsule().fill(RefColor.white).frame(height: 10)
                                    Capsule().fill(RefColor.accentText).frame(width: geo.size.width * 0.6, height: 10)
                                }
                            }.frame(height: 10)
                            Text("60%").refFont(.s12, .bold).foregroundColor(RefColor.accentText)
                        }
                        Text("目標 HK$300・已儲蓄進度獨立記錄（唔會因日常收支自動加減）").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    .padding(16).background(RefColor.savingsGoalBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.card))

                    HStack(spacing: 12) {
                        Button { openEntrySheet("in") } label: {
                            Text("＋ 入錢").refFont(.s16, .bold).foregroundColor(RefColor.white).frame(maxWidth: .infinity).frame(height: 46).background(RefColor.ctaGradient).clipShape(Capsule())
                        }
                        Button { openEntrySheet("out") } label: {
                            Text("－ 使錢").refFont(.s16, .bold).foregroundColor(RefColor.accentText).frame(maxWidth: .infinity).frame(height: 46).background(RefColor.peachActionBg).clipShape(Capsule())
                        }
                    }

                    if !savedBanner.isEmpty {
                        Text(savedBanner).refFont(.s13, .semibold).foregroundColor(RefColor.successInk)
                            .padding(12).frame(maxWidth: .infinity, alignment: .leading).background(RefColor.successSoft).clipShape(RoundedRectangle(cornerRadius: 14))
                    }

                    InfoCard(title: "收支紀錄") {
                        ForEach(store.bankEntries.filter { $0.childId == selectedChildId }, id: \.id) { e in
                            HStack {
                                VStack(alignment: .leading, spacing: 4) {
                                    Text(e.note).refFont(.s14, .medium).foregroundColor(RefColor.ink)
                                    Text(e.dateLabel).refFont(.s11).foregroundColor(RefColor.inkSecondary)
                                }
                                Spacer()
                                Text("\(e.kind == "in" ? "+" : "-")HK$\(e.amountHkd)").refFont(.s16, .bold).foregroundColor(e.kind == "in" ? RefColor.liveInk : RefColor.inkSecondary)
                            }
                            .padding(.vertical, 4)
                            DashedLine(color: RefColor.hairlineCool)
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .sheet(item: Binding(get: { sheetKind.map { SheetId(id: $0) } }, set: { sheetKind = $0?.id })) { item in
            let isIn = item.id == "in"
            let opts = isIn ? notesIn : notesOut
            SheetPanel(title: isIn ? "入錢（收入記帳）" : "使錢（支出記帳）") {
                Text("金額：HK$\(amount)").refFont(.s18, .semibold).foregroundColor(RefColor.ink)
                Stepper("數量 HK$\(amount)", value: $amount, in: 1...1000).refFont(.s16, .semibold)
                Text("原因").refFont(.s14).foregroundColor(RefColor.inkSecondary)
                FlowLayout(spacing: 8) {
                    ForEach(opts, id: \.self) { n in PillChip(title: n, selected: note == n) { note = n } }
                }
                Button { parentConfirmed.toggle() } label: {
                    HStack(spacing: 10) {
                        Image(systemName: parentConfirmed ? "checkmark.square.fill" : "square").font(.system(size: 22)).foregroundColor(parentConfirmed ? RefColor.ctaStart : RefColor.tabInactive)
                        Text("家長已確認").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                    }
                    .padding(12).frame(maxWidth: .infinity, alignment: .leading).contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                AaPrimaryButton(title: "儲存記錄", isEnabled: parentConfirmed && amount > 0) {
                    store.addBankEntry(childId: selectedChildId, kind: isIn ? "in" : "out", amount: amount, note: note)
                    savedBanner = "已記錄\(isIn ? "入錢" : "使錢") HK$\(amount)（\(note)），結餘已更新"
                    sheetKind = nil
                    store.showToast("已儲存小銀行記錄")
                }
            }
            .onAppear { if !opts.contains(note) { note = opts[0] } }
        }
    }

    private func openEntrySheet(_ kind: String) {
        parentConfirmed = false
        note = kind == "in" ? notesIn[0] : notesOut[0]
        sheetKind = kind
    }
}
