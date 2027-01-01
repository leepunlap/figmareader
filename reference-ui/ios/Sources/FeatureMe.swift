import SwiftUI

struct MeMenuRowItem: Identifiable {
    let id = UUID()
    let icon: String
    let label: String
    var trailingText: String? = nil
    var danger: Bool = false
    let action: () -> Void
}

struct MeView: View {
    @EnvironmentObject var store: AppStore
    @State private var showLogoutConfirm = false

    private var tierLabel: String {
        switch store.userTier {
        case "vip": return "VIP"
        case "svip": return "SVIP"
        case "ssvip": return "SSVIP"
        default: return "Free"
        }
    }

    private var menuItems: [MeMenuRowItem] {
        [
            MeMenuRowItem(icon: "bell.badge", label: "訊息通知", action: { store.push("/proto/notifications") }),
            MeMenuRowItem(icon: "trophy", label: "我的活動和比賽", action: { store.push("/proto/matches/mine") }),
            MeMenuRowItem(icon: "heart", label: "我的收藏", action: { store.push("/proto/me/favorites") }),
            MeMenuRowItem(icon: "star.circle", label: "我的米星", trailingText: "\(store.starBalance)", action: { store.push("/proto/stars") }),
            MeMenuRowItem(icon: "doc.text", label: "我的文件", action: { store.push("/proto/me/documents") }),
            MeMenuRowItem(icon: "checklist", label: "我的任務包", action: { store.push("/proto/tasks/mine") }),
            MeMenuRowItem(icon: "ticket", label: "核銷", action: { store.showToast("核銷功能稍後開放（round-two 提示）") }),
            MeMenuRowItem(icon: "gift", label: "邀請好友", action: { store.push("/proto/invite") }),
            MeMenuRowItem(icon: "briefcase", label: "合作與夥伴", action: { store.push("/proto/me/partner") }),
            MeMenuRowItem(icon: "gearshape", label: "設定", action: { store.push("/proto/me/settings") }),
            MeMenuRowItem(icon: "rectangle.portrait.and.arrow.right", label: "登出", danger: true, action: { showLogoutConfirm = true })
        ]
    }

    var body: some View {
        ScrollView {
            VStack(spacing: 0) {
                VStack(spacing: 8) {
                    HStack {
                        Spacer()
                        Button { store.push("/proto/hub") } label: {
                            Text("目錄").refFont(.s12, .semibold).foregroundColor(RefColor.meTitleBrown)
                                .padding(.horizontal, 12).padding(.vertical, 6).background(RefColor.white.opacity(0.85)).clipShape(Capsule())
                        }
                        Button { store.push("/proto/me/settings") } label: {
                            Image(systemName: "gearshape").font(.system(size: 20)).foregroundColor(RefColor.meTitleBrown)
                                .frame(width: 36, height: 36).background(RefColor.white.opacity(0.85)).clipShape(Circle())
                        }
                    }
                    HStack(alignment: .center, spacing: 8) {
                        VStack(alignment: .leading, spacing: 6) {
                            Text("在這裡").refFont(.s22, .bold).foregroundColor(RefColor.meTitleBrown)
                            Text("收藏家的每一份陪伴").refFont(.s18, .semibold).foregroundColor(RefColor.meTitleBrown).lineLimit(2)
                            Text("家長模式・\(store.lang == .zhHK ? "zh-HK" : "en")").refFont(.s12).foregroundColor(RefColor.accentText)
                        }
                        .frame(maxWidth: .infinity, alignment: .leading)
                        refImage("me_hero").resizable().scaledToFit().frame(width: 138, height: 100)
                    }
                    .padding(.horizontal, RefSpace.meGutter)
                    .padding(.bottom, 20)
                }
                .background(RefColor.meBandGradient)

                VStack(spacing: 14) {
                    HStack(spacing: 12) {
                        Button { store.push("/proto/me/profile") } label: {
                            ZStack {
                                Circle().fill(RefColor.peachActionBg).frame(width: 80, height: 80)
                                Text(String(store.userName.prefix(1))).refFont(.s28, .bold).foregroundColor(RefColor.accentText)
                            }
                            .overlay(Circle().stroke(RefColor.white, lineWidth: 4))
                        }
                        .buttonStyle(.plain)
                        Button { store.push("/proto/me/family/invite") } label: {
                            Text("＋ 邀請家人").refFont(.s14, .semibold).foregroundColor(RefColor.ink)
                                .lineLimit(1).fixedSize(horizontal: true, vertical: false)
                                .padding(.horizontal, 16).frame(height: 40)
                                .background(RefColor.white).clipShape(Capsule())
                                .overlay(Capsule().stroke(RefColor.hairline, lineWidth: 1))
                        }
                        .buttonStyle(.plain)
                        Spacer()
                    }
                    .padding(.top, -34)
                    .padding(.horizontal, RefSpace.meGutter)

                    VStack(spacing: 14) {
                        familyStrip
                        familyProgressCard
                        membershipPanel
                        menuCard
                        reportBanner
                        contactBanner
                    }
                    .padding(.horizontal, RefSpace.meGutter)
                    .padding(.bottom, 28)
                }
            }
        }
        .background(RefColor.pageBg)
        .scrollBounceBehavior(.basedOnSize)
        .alert("確定登出？", isPresented: $showLogoutConfirm) {
            Button("取消", role: .cancel) {}
            Button("確定登出", role: .destructive) {
                store.isLoggedIn = false
                store.goTab("/proto/sign-in")
            }
        } message: {
            Text("登出後可以喺登入頁用示範帳號重新登入。")
        }
    }

    private var familyStrip: some View {
        Button { store.push("/proto/home/family-members") } label: {
            HStack(spacing: 12) {
                ZStack {
                    RoundedRectangle(cornerRadius: 14).fill(RefColor.peachActionBg).frame(width: 44, height: 44)
                    Image(systemName: "person.3.fill").font(.system(size: 20)).foregroundColor(RefColor.accentText)
                }
                VStack(alignment: .leading, spacing: 4) {
                    Text("我的家庭成員").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                    Text("\(store.children.filter { $0.isHousehold }.count)個小朋友").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                }
                Spacer()
                HStack(spacing: 4) {
                    ForEach(store.children.filter { $0.isHousehold }.prefix(3), id: \.id) { c in
                        InitialDisc(text: c.name, size: 34, bg: RefColor.tint(named: c.tint), ink: RefColor.tintInk(named: c.tint))
                    }
                }
                Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
            }
            .padding(16)
            .background(RefColor.card)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
        }
        .buttonStyle(.plain)
    }

    private var familyProgressCard: some View {
        let pct = store.familyCompletionPct
        return VStack(alignment: .leading, spacing: 10) {
            HStack {
                Text("家庭信息完成度").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                Spacer()
                Text("\(pct)%").refFont(.s16, .bold).foregroundColor(RefColor.accentText)
            }
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    Capsule().fill(RefColor.peachActionBg).frame(height: 10)
                    Capsule().fill(RefColor.ctaGradient).frame(width: max(10, geo.size.width * CGFloat(pct) / 100), height: 10)
                }
            }
            .frame(height: 10)
            AaPrimaryButton(title: pct < 100 ? "補充家庭信息" : "我的家庭信息") { store.push("/proto/account/area") }
        }
        .padding(16)
        .background(RefColor.card)
        .clipShape(RoundedRectangle(cornerRadius: RefRadius.card, style: .continuous))
        .overlay(RoundedRectangle(cornerRadius: RefRadius.card).stroke(pct < 100 ? RefColor.plannedRing.opacity(0.45) : RefColor.liveRing.opacity(0.5), lineWidth: 1))
    }

    private var membershipPanel: some View {
        VStack(alignment: .leading, spacing: 10) {
            HStack {
                Text("會員權益").refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                Spacer()
                StatusPill(text: tierLabel, bg: RefColor.peachActionBg, ink: RefColor.accentText)
            }
            Text(store.userTier == "free" ? "目前係 Free 會員，升級 VIP／SVIP／SSVIP 解鎖更多 AI 提問配額。" : "已啟用 \(tierLabel) 會員權益（示範）。")
                .refFont(.s13).foregroundColor(RefColor.inkSecondary)
            Button { store.push("/proto/vip") } label: {
                Text(store.userTier == "free" ? "立即開通・睇全部權益 ›" : "睇全部權益 ›").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
            }
        }
        .padding(16)
        .cardStyle(radius: RefRadius.group)
    }

    private var menuCard: some View {
        VStack(spacing: 0) {
            ForEach(Array(menuItems.enumerated()), id: \.element.id) { idx, item in
                Button(action: item.action) {
                    HStack(spacing: 12) {
                        Image(systemName: item.icon).font(.system(size: 20)).foregroundColor(item.danger ? RefColor.danger : RefColor.accentText).frame(width: 24)
                        Text(item.label).refFont(.s16, .medium).foregroundColor(item.danger ? RefColor.danger : RefColor.ink)
                        Spacer()
                        if let t = item.trailingText { Text(t).refFont(.s14).foregroundColor(RefColor.inkSecondary) }
                        if !item.danger {
                            Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
                        }
                    }
                    .padding(.horizontal, 16)
                    .frame(minHeight: 58)
                    .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                if idx < menuItems.count - 1 {
                    DashedLine().padding(.horizontal, 16)
                }
            }
        }
        .background(RefColor.card)
        .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
    }

    private var reportBanner: some View {
        Button { store.push("/proto/me/family-report") } label: {
            HStack(spacing: 8) {
                VStack(alignment: .leading, spacing: 6) {
                    Text("我家庭嘅報告").refFont(.s20, .bold).foregroundColor(RefColor.white)
                    Text("用天賦，指引家庭的成長方向").refFont(.s13, .medium).foregroundColor(RefColor.white).lineLimit(2)
                }
                .frame(maxWidth: .infinity, alignment: .leading)
                refImage("me_report").resizable().scaledToFit().frame(width: 88, height: 88)
            }
            .padding(16)
            .background(RefColor.meReportGradient)
            .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
        }
        .buttonStyle(.plain)
    }

    private var contactBanner: some View {
        HStack(spacing: 8) {
            VStack(alignment: .leading, spacing: 8) {
                Text("我們很在意你的想法").refFont(.s18, .bold).foregroundColor(RefColor.ink).lineLimit(2)
                Text("有建議或問題？隨時話俾我哋知。").refFont(.s12).foregroundColor(RefColor.inkSecondary).lineLimit(2)
                Button { store.push("/proto/me/contact") } label: {
                    Text("聯繫我們").refFont(.s16, .bold).foregroundColor(RefColor.white)
                        .padding(.horizontal, 16).frame(height: 36)
                        .background(RefColor.whatsappGreen).clipShape(Capsule())
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
            refImage("me_contact").resizable().scaledToFit().frame(width: 104, height: 116)
        }
        .padding(16)
        .background(RefColor.meContactGradient)
        .clipShape(RoundedRectangle(cornerRadius: RefRadius.group, style: .continuous))
        .contentShape(Rectangle())
        .onTapGesture { store.push("/proto/me/contact") }
    }
}

struct MeProfileView: View {
    @EnvironmentObject var store: AppStore
    @State private var editingName = ""
    @State private var isEditing = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "個人資料")
            ScrollView {
                VStack(spacing: 14) {
                    InfoCard {
                        HStack(spacing: 14) {
                            InitialDisc(text: store.userName, size: 64, bg: RefColor.peachActionBg, ink: RefColor.accentText)
                            VStack(alignment: .leading, spacing: 6) {
                                Text(store.userName).refFont(.s22, .bold).foregroundColor(RefColor.ink)
                                HStack(spacing: 6) {
                                    StatusPill(text: store.userTier.uppercased(), bg: RefColor.peachActionBg, ink: RefColor.accentText)
                                    StatusPill(text: FakeData.user.learnerTagZh, bg: RefColor.lavenderSoft, ink: RefColor.scriptPurple)
                                }
                            }
                            Spacer()
                        }
                    }
                    InfoCard(title: "顯示名稱") {
                        if isEditing {
                            TextField("顯示名稱", text: $editingName).refFont(.s16).padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.field))
                            AaPrimaryButton(title: "儲存名稱", isEnabled: !editingName.trimmingCharacters(in: .whitespaces).isEmpty) {
                                store.userName = editingName.trimmingCharacters(in: .whitespaces)
                                isEditing = false
                                store.showToast("已更新顯示名稱")
                            }
                        } else {
                            KeyValueRow(key: "名稱", value: store.userName)
                            Button { editingName = store.userName; isEditing = true } label: {
                                Text("編輯名稱").refFont(.s14, .semibold).foregroundColor(RefColor.accentText)
                            }
                        }
                        KeyValueRow(key: "學習者標籤", value: FakeData.user.learnerTagZh)
                        KeyValueRow(key: "帳戶性質", value: "本地示範帳戶")
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct SettingsGroupRow: View {
    let title: String
    var rightText: String? = nil
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack {
                Text(title).refFont(.s16).foregroundColor(RefColor.ink)
                Spacer()
                if let r = rightText { Text(r).refFont(.s14).foregroundColor(RefColor.inkSecondary) }
                Image(systemName: "chevron.right").font(.system(size: 14)).foregroundColor(RefColor.tabInactive)
            }
            .padding(.horizontal, 16).frame(minHeight: 56).contentShape(Rectangle())
        }
        .buttonStyle(.plain)
    }
}

struct MeSettingsView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "設定")
            ScrollView {
                VStack(spacing: 16) {
                    InfoCard(title: "外觀") {
                        HStack(spacing: 8) {
                            PillChip(title: "跟系統", selected: store.appearanceMode == "system") { store.appearanceMode = "system" }
                            PillChip(title: "淺色", selected: store.appearanceMode == "light") { store.appearanceMode = "light" }
                        }
                    }
                    VStack(spacing: 0) {
                        SettingsGroupRow(title: "通知設定") { store.push("/proto/me/settings/notifications") }
                        DashedLine(color: RefColor.hairlineCool).padding(.horizontal, 16)
                        SettingsGroupRow(title: "私隱設定") { store.push("/proto/me/settings/privacy") }
                        DashedLine(color: RefColor.hairlineCool).padding(.horizontal, 16)
                        SettingsGroupRow(title: "語言", rightText: store.lang == .zhHK ? "繁體中文" : "English") { store.push("/proto/me/language") }
                        DashedLine(color: RefColor.hairlineCool).padding(.horizontal, 16)
                        SettingsGroupRow(title: "聯繫我們") { store.push("/proto/me/contact") }
                        DashedLine(color: RefColor.hairlineCool).padding(.horizontal, 16)
                        SettingsGroupRow(title: "關於Aimeee") { store.push("/proto/me/about") }
                    }
                    .cardStyle(radius: RefRadius.group)

                    SettingsGroupRow(title: "切換角色／返回目錄") { store.push("/proto/hub") }
                        .cardStyle(radius: RefRadius.group)
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct MeNotificationSettingsView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "通知設定")
            ScrollView {
                VStack(spacing: 12) {
                    InfoCard {
                        Toggle("活動提醒", isOn: $store.notifActivity).refFont(.s16).tint(RefColor.ctaStart)
                        Text("課程、活動同比賽開始前提醒你").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        Divider()
                        Toggle("每週摘要", isOn: $store.notifWeekly).refFont(.s16).tint(RefColor.ctaStart)
                        Text("每星期一次家庭日程摘要").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                        Divider()
                        Toggle("安靜時段", isOn: $store.notifQuiet).refFont(.s16).tint(RefColor.ctaStart)
                        if store.notifQuiet {
                            KeyValueRow(key: "安靜時間", value: "22:00 – 翌日 07:00")
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
    }
}

struct MePrivacyView: View {
    @EnvironmentObject var store: AppStore
    @State private var exportText: String = ""
    @State private var showDeleteConfirm = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "私隱設定")
            ScrollView {
                VStack(spacing: 14) {
                    InfoCard(title: "資料偏好") {
                        Toggle("個人化內容建議", isOn: $store.privacyPersonalised).refFont(.s16).tint(RefColor.ctaStart)
                        Text("所有設定只儲存喺呢次示範 Session 記憶體。").refFont(.s12).foregroundColor(RefColor.inkSecondary)
                    }
                    InfoCard(title: "匯出我的資料") {
                        Text("喺本機即時產生 JSON 預覽，不會經網絡上傳任何資料。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        AaPrimaryButton(title: "匯出我的資料") {
                            exportText = store.exportPrivacyJSON()
                            store.showToast("已產生本機 JSON 預覽（示範）")
                        }
                        if !exportText.isEmpty {
                            Text(exportText).refFont(.s12).foregroundColor(RefColor.ink).textSelection(.enabled)
                                .frame(maxWidth: .infinity, alignment: .leading)
                                .padding(12).background(RefColor.inputBg).clipShape(RoundedRectangle(cornerRadius: RefRadius.small))
                        }
                    }
                    InfoCard(title: "刪除帳號申請") {
                        if store.deletePending {
                            HStack {
                                StatusPill(text: "處理中（示範）", bg: RefColor.amberBadgeBg, ink: RefColor.amberBadgeInk)
                                Spacer()
                            }
                            Text("你的刪除申請狀態只作本機示範，撳下方按鈕可撤回。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            AaPrimaryButton(title: "撤回申請") { store.deletePending = false; store.showToast("已撤回刪除申請") }
                        } else {
                            Text("提出申請後會顯示處理中狀態，你亦可隨時撤回。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                            Button { showDeleteConfirm = true } label: {
                                Text("申請刪除帳號").refFont(.s16, .semibold).foregroundColor(RefColor.danger)
                                    .frame(maxWidth: .infinity).frame(height: 48).background(RefColor.card).clipShape(Capsule())
                                    .overlay(Capsule().stroke(RefColor.danger, lineWidth: 1))
                            }
                        }
                    }
                }
                .padding(16)
            }
        }
        .background(RefColor.pageBg)
        .alert("確定提交刪除申請？", isPresented: $showDeleteConfirm) {
            Button("取消", role: .cancel) {}
            Button("確認申請", role: .destructive) { store.deletePending = true }
        } message: {
            Text("呢個只係示範狀態切換，唔會刪除任何真實帳戶。")
        }
    }
}

struct MeLanguageView: View {
    @EnvironmentObject var store: AppStore

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "語言 / Language")
            VStack(spacing: 14) {
                VStack(spacing: 0) {
                    Button { store.setLanguage(.zhHK) } label: {
                        HStack {
                            Text("繁體中文（香港）").refFont(.s16).foregroundColor(RefColor.ink)
                            Spacer()
                            Image(systemName: store.lang == .zhHK ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(store.lang == .zhHK ? RefColor.ctaStart : RefColor.chipPlainBorder)
                        }
                        .padding(16).contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    Divider().padding(.horizontal, 16)
                    Button { store.setLanguage(.en) } label: {
                        HStack {
                            Text("English").refFont(.s16).foregroundColor(RefColor.ink)
                            Spacer()
                            Image(systemName: store.lang == .en ? "checkmark.circle.fill" : "circle").font(.system(size: 22)).foregroundColor(store.lang == .en ? RefColor.ctaStart : RefColor.chipPlainBorder)
                        }
                        .padding(16).contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                }
                .cardStyle(radius: RefRadius.group)

                Text("注意：切換成 English 會即時翻譯 TabBar 與常用按鈕，Helper 角色預設使用 English。")
                    .refFont(.s12).foregroundColor(RefColor.inkSecondary)
                AaPrimaryButton(title: "確定") { store.back() }
            }
            .padding(16)
            Spacer()
        }
        .background(RefColor.pageBg)
    }
}

struct MeFavoritesView: View {
    @EnvironmentObject var store: AppStore
    @State private var showExpired = false

    var body: some View {
        VStack(spacing: 0) {
            TopBarPlain(title: "我的收藏")
            HStack(spacing: 8) {
                PillChip(title: "全部", selected: !showExpired) { showExpired = false }
                PillChip(title: "已失效示例", selected: showExpired) { showExpired = true }
                Spacer()
            }
            .padding(.horizontal, 16).padding(.vertical, 8)

            ScrollView {
                VStack(spacing: 12) {
                    if showExpired {
                        InfoCard(title: "兒童聖誕市集（去年場次）") {
                            HStack { StatusPill(text: "已失效", bg: RefColor.coolChipBg, ink: RefColor.inkSecondary); Spacer() }
                            Text("活動已結束，收藏只供回顧。").refFont(.s13).foregroundColor(RefColor.inkSecondary)
                        }
                    } else {
                        let favCourses = FakeData.courses.filter { store.favoriteCourseIds.contains($0.id) }
                        let favActs = FakeData.activities.filter { store.favoriteActivityIds.contains($0.id) }
                        if favCourses.isEmpty && favActs.isEmpty {
                            EmptyStateCard(title: "暫時冇收藏項目", subtitle: "喺課程或活動頁加入收藏後會喺呢度見到。", buttonLabel: "去發現課程") { store.push("/proto/courses") }
                        }
                        ForEach(favCourses, id: \.id) { c in
                            InfoCard {
                                HStack {
                                    Button { store.push("/proto/courses/course/\(c.id)") } label: {
                                        VStack(alignment: .leading, spacing: 4) {
                                            Text(c.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                            Text(c.orgName).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                        }
                                    }.buttonStyle(.plain)
                                    Spacer()
                                    Button { store.favoriteCourseIds.remove(c.id); store.showToast("已移除收藏") } label: {
                                        Text("移除").refFont(.s12, .semibold).foregroundColor(RefColor.danger).padding(.horizontal, 10).padding(.vertical, 6).background(RefColor.privacyBoxBg).clipShape(Capsule())
                                    }
                                }
                            }
                        }
                        ForEach(favActs, id: \.id) { a in
                            InfoCard {
                                HStack {
                                    Button { store.push("/proto/play/\(a.id)") } label: {
                                        VStack(alignment: .leading, spacing: 4) {
                                            Text(a.title).refFont(.s16, .semibold).foregroundColor(RefColor.ink)
                                            Text(a.dateRangeLabel).refFont(.s12).foregroundColor(RefColor.inkSecondary)
                                        }
                                    }.buttonStyle(.plain)
                                    Spacer()
                                    Button { store.favoriteActivityIds.remove(a.id); store.showToast("已移除收藏") } label: {
                                        Text("移除").refFont(.s12, .semibold).foregroundColor(RefColor.danger).padding(.horizontal, 10).padding(.vertical, 6).background(RefColor.privacyBoxBg).clipShape(Capsule())
                                    }
                                }
                            }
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
