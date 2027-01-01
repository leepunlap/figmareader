import SwiftUI

@main
struct AimeeeReferenceApp: App {
    @StateObject private var store = AppStore()

    var body: some Scene {
        WindowGroup {
            RootView()
                .environmentObject(store)
        }
    }
}

struct RootView: View {
    @EnvironmentObject var store: AppStore

    private func segment(after prefix: String, in path: String) -> String {
        path.replacingOccurrences(of: prefix, with: "").split(separator: "/").first.map(String.init) ?? ""
    }

    private func routeContent(_ route: RouteItem) -> AnyView {
        let path = route.path
        if path.contains("/enroll") || path == "/proto/enroll" {
            return AnyView(EnrollmentView(route: route))
        }
        switch path {
        case "/proto/home": return AnyView(HomeView())
        case "/proto/hub": return AnyView(HubView())
        case "/proto/search": return AnyView(SearchView(route: route))
        case "/proto/wishes": return AnyView(WishesView(route: route))

        case "/proto/courses": return AnyView(CoursesView(route: route))
        case "/proto/courses/compare": return AnyView(CourseCompareView())
        case "/proto/play/activities": return AnyView(ActivitiesView())
        case "/proto/matches": return AnyView(MatchesView())
        case "/proto/matches/mine": return AnyView(MineOrdersView())
        case "/proto/matches/mine/certs": return AnyView(CertsListView())
        case "/proto/schools": return AnyView(SchoolsView())

        case "/proto/me":
            return AnyView(MeView())
        case "/proto/me/profile": return AnyView(MeProfileView())
        case "/proto/me/settings": return AnyView(MeSettingsView())
        case "/proto/me/settings/notifications": return AnyView(MeNotificationSettingsView())
        case "/proto/me/settings/privacy": return AnyView(MePrivacyView())
        case "/proto/me/language": return AnyView(MeLanguageView())
        case "/proto/me/favorites": return AnyView(MeFavoritesView())
        case "/proto/home/family-members": return AnyView(FamilyMembersView())
        case "/proto/me/family/invite": return AnyView(FamilyInviteView())
        case "/proto/invite": return AnyView(InviteView())
        case "/proto/invite/records": return AnyView(InviteRecordsView())
        case "/proto/me/documents": return AnyView(DocumentsView())
        case "/proto/me/children":
            if route.params["child"] != nil { return AnyView(ChildDetailView(route: route)) }
            return AnyView(ChildrenListView())
        case "/proto/me/child": return AnyView(ChildFormView(route: route))
        case "/proto/me/family-report": return AnyView(FamilyReportView())
        case "/proto/me/contact": return AnyView(MeContactView())
        case "/proto/me/about": return AnyView(MeAboutView())
        case "/proto/me/partner": return AnyView(PartnerView())
        case "/proto/account/area": return AnyView(AccountAreaView())
        case "/proto/notifications": return AnyView(NotificationsView())
        case "/proto/sign-in": return AnyView(SignInView())

        case "/proto/vip": return AnyView(VIPView(route: route))
        case "/proto/stars": return AnyView(StarsView())
        case "/proto/stars/records": return AnyView(StarRecordsView())
        case "/proto/stars/shop":
            if let pid = route.params["product"] { return AnyView(StarProductDetailView(productId: pid)) }
            return AnyView(StarShopView())
        case "/proto/ai-tools": return AnyView(AIToolsHubView())
        case "/proto/ai-tools/rewards": return AnyView(RewardsView())
        case "/proto/ai-tools/bank": return AnyView(BankView())

        case "/proto/chat/pick": return AnyView(ChatPickerView())
        case "/proto/chat": return AnyView(ChatView())
        case "/proto/calendar": return AnyView(CalendarView())
        case "/proto/calendar/helper": return AnyView(CalendarHelperView(route: route))

        case "/proto/parenting": return AnyView(ParentingHubView())
        case "/proto/parenting/pregnancy": return AnyView(PregnancyDiaryView())
        case "/proto/parenting/vomit": return AnyView(VomitLogView())
        case "/proto/parenting/baby-log": return AnyView(BabyLogView(route: route))
        case "/proto/parenting/timeline": return AnyView(TimelineView())
        case "/proto/parenting/vaccines": return AnyView(VaccinesView())
        case "/proto/parenting/kicks": return AnyView(KicksView())
        case "/proto/parenting/mum-log": return AnyView(MumLogView())

        case "/proto/tasks": return AnyView(TasksHomeView())
        case "/proto/tasks/mine": return AnyView(TasksMineView())
        case "/proto/tasks/day": return AnyView(TaskDayView(dayNumber: 1))

        case "/proto/helper": return AnyView(HelperView())
        case "/proto/helper/log": return AnyView(HelperLogView())
        case "/proto/nanny": return AnyView(NannyView())
        case "/proto/grandparent": return AnyView(GrandparentView())
        case "/proto/driver": return AnyView(DriverView())
        case "/proto/staff": return AnyView(StaffView())
        default: break
        }

        if path.hasPrefix("/proto/courses/course/") {
            return AnyView(CourseDetailView(courseId: segment(after: "/proto/courses/course/", in: path)))
        }
        if path.hasPrefix("/proto/courses/org/") {
            return AnyView(OrgDetailView(orgId: segment(after: "/proto/courses/org/", in: path)))
        }
        if path.hasPrefix("/proto/play/") {
            return AnyView(PlayDetailView(id: segment(after: "/proto/play/", in: path)))
        }
        if path.hasPrefix("/proto/matches/orders/") {
            return AnyView(OrderDetailView(orderId: segment(after: "/proto/matches/orders/", in: path)))
        }
        if path.hasPrefix("/proto/matches/mine/certs/") {
            return AnyView(CertDetailView(certId: segment(after: "/proto/matches/mine/certs/", in: path)))
        }
        if path.hasPrefix("/proto/matches/") {
            let id = segment(after: "/proto/matches/", in: path)
            return AnyView(MatchDetailView(match: FakeData.matches.first(where: { $0.id == id }) ?? FakeData.matches[0], route: route))
        }
        if path.hasPrefix("/proto/schools/") {
            return AnyView(SchoolDetailView(id: segment(after: "/proto/schools/", in: path)))
        }
        if path.hasPrefix("/proto/me/children/") {
            return AnyView(ChildDetailView(route: route))
        }
        if path.hasPrefix("/proto/stars/shop/") {
            return AnyView(StarProductDetailView(productId: segment(after: "/proto/stars/shop/", in: path)))
        }
        if path.hasPrefix("/proto/tasks/day/") {
            let id = segment(after: "/proto/tasks/day/", in: path)
            return AnyView(TaskDayView(dayNumber: Int(id) ?? 1))
        }
        if path.hasPrefix("/proto/tasks/"), let n = Int(segment(after: "/proto/tasks/", in: path)) {
            return AnyView(TaskDayView(dayNumber: n))
        }
        if path.hasPrefix("/proto/parenting/") {
            let k = segment(after: "/proto/parenting/", in: path)
            return AnyView(ParentingSimpleListView(kind: k))
        }
        return AnyView(ModuleInfoView(route: route))
    }

    private var showGlobalBar: Bool {
        let r = store.currentRoute
        let hasFooter = routeHasOwnDetailFooter(path: r.path, params: r.params)
        return globalTabVisible(path: r.path, roleIsFamily: store.roleIsFamily, hasOwnDetailFooter: hasFooter)
    }

    var body: some View {
        VStack(spacing: 0) {
            routeContent(store.currentRoute)
                .id(store.currentRoute.id)
                .frame(maxWidth: .infinity, maxHeight: .infinity)
            if showGlobalBar {
                BottomTabBar5()
            }
        }
        .background(RefColor.pageBg)
        .overlay(alignment: .bottom) {
            if let toast = store.toast {
                Text(toast.text)
                    .refFont(.s14, .medium)
                    .foregroundColor(RefColor.white)
                    .padding(.horizontal, 18).padding(.vertical, 12)
                    .background(RefColor.ink.opacity(0.92))
                    .clipShape(Capsule())
                    .shadow(radius: 6, y: 3)
                    .padding(.horizontal, 24)
                    .padding(.bottom, showGlobalBar ? 112 : 36)
                    .transition(.opacity)
                    .allowsHitTesting(false)
            }
        }
        .animation(.easeInOut(duration: 0.2), value: store.toast)
    }
}
