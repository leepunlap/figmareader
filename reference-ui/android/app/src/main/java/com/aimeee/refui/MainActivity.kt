package com.aimeee.refui

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.key
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.aimeee.refui.data.FakeData
import com.aimeee.refui.screens.*
import com.aimeee.refui.state.AppStore
import com.aimeee.refui.state.LocalStore
import com.aimeee.refui.ui.AimeeeTheme
import com.aimeee.refui.ui.RefColors
import com.aimeee.refui.ui.RefShapes
import com.aimeee.refui.ui.RefType
import com.aimeee.refui.ui.components.Txt
import kotlinx.coroutines.delay

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val routeExtra = intent?.getStringExtra("route")
        val roleExtra = intent?.getStringExtra("role")
        setContent {
            AimeeeTheme {
                val store = remember { AppStore() }
                LaunchedEffect(Unit) {
                    if (!roleExtra.isNullOrBlank() && FakeData.roles.any { it.id == roleExtra }) {
                        store.setRole(roleExtra, navigate = routeExtra.isNullOrBlank())
                    }
                    if (!routeExtra.isNullOrBlank()) {
                        if (store.currentRoute == "/proto/home" && store.backStack.value.size == 1) {
                            store.replaceRoute(routeExtra)
                        } else {
                            store.pushRoute(routeExtra)
                        }
                    }
                }
                CompositionLocalProvider(LocalStore provides store) {
                    Box(modifier = Modifier.fillMaxSize().background(RefColors.pageBg)) {
                        BackHandler(enabled = store.backStack.value.size > 1) {
                            store.popRoute()
                        }
                        RouteHost()
                        ToastHost()
                    }
                }
            }
        }
    }
}

@Composable
fun ToastHost() {
    val store = LocalStore.current
    val msg = store.toast.value
    LaunchedEffect(msg) {
        if (msg != null) {
            delay(2400)
            if (store.toast.value == msg) store.toast.value = null
        }
    }
    if (msg != null) {
        Box(modifier = Modifier.fillMaxSize().statusBarsPadding().padding(top = 48.dp, start = 24.dp, end = 24.dp), contentAlignment = Alignment.TopCenter) {
            Surface(shape = RefShapes.pill, color = RefColors.ink, shadowElevation = 6.dp) {
                Txt(msg, RefType.s13, RefColors.surfaceCard, modifier = Modifier.padding(horizontal = 18.dp, vertical = 12.dp))
            }
        }
    }
}

@Composable
fun RouteHost() {
    val store = LocalStore.current
    val entry = store.currentEntry
    val p = entry.path
    val segs = entry.segments

    key(entry.raw) {
        when {
            p == "/proto/home" -> HomeScreen()
            p == "/proto/hub" -> DirectoryScreen()
            p == "/proto/search" -> SearchScreen()
            p == "/proto/notifications" -> NotificationsScreen()

            p == "/proto/courses" -> CoursesScreen(entry.param("tab"))
            p == "/proto/courses/compare" -> CompareScreen()
            segs.size == 4 && segs[1] == "courses" && segs[2] == "course" -> CourseDetailScreen(entry.seg(3))
            segs.size == 4 && segs[1] == "courses" && segs[2] == "org" -> OrgDetailScreen(entry.seg(3))

            p == "/proto/play/activities" -> ActivitiesListScreen()
            segs.size == 4 && segs[1] == "play" && segs[3] == "enroll" -> EnrollScreen("play", entry.seg(2), entry.param("kind"), entry.param("step"))
            segs.size == 3 && segs[1] == "play" -> PlayDetailScreen(entry.seg(2))

            p == "/proto/matches" -> MatchesListScreen()
            p == "/proto/matches/mine" -> MyMatchesScreen()
            p == "/proto/matches/mine/certs" -> CertsListScreen()
            segs.size == 5 && segs[1] == "matches" && segs[2] == "mine" && segs[3] == "certs" -> CertDetailScreen(entry.seg(4))
            segs.size == 4 && segs[1] == "matches" && segs[2] == "orders" -> OrderDetailScreen(entry.seg(3))
            segs.size == 4 && segs[1] == "matches" && segs[3] == "enroll" -> EnrollScreen("match", entry.seg(2), entry.param("kind"), entry.param("step"))
            segs.size == 3 && segs[1] == "matches" -> MatchDetailScreen(entry.seg(2), entry.param("state"))

            p == "/proto/schools" -> SchoolsListScreen()
            segs.size == 3 && segs[1] == "schools" -> SchoolDetailScreen(entry.seg(2))

            p == "/proto/wishes" -> WishesScreen(entry.param("view"))

            p == "/proto/me" -> MeScreen()
            p == "/proto/me/profile" -> MeProfileScreen()
            p == "/proto/me/settings" -> MeSettingsScreen()
            p == "/proto/me/settings/notifications" -> MeNotifSettingsScreen()
            p == "/proto/me/settings/privacy" -> MePrivacyScreen()
            p == "/proto/me/language" -> MeLanguageScreen()
            p == "/proto/me/favorites" -> MeFavoritesScreen()
            p == "/proto/home/family-members" -> FamilyMembersScreen()
            p == "/proto/me/family/invite" -> FamilyInviteScreen()
            p == "/proto/invite" -> FriendInviteScreen()
            p == "/proto/invite/records" -> InviteRecordsScreen()
            p == "/proto/me/documents" -> DocumentsScreen()
            p == "/proto/me/children" -> ChildrenListScreen()
            p == "/proto/me/child" -> ChildFormScreen(entry.param("child"))
            segs.size == 4 && segs[1] == "me" && segs[2] == "children" -> ChildDetailScreen(entry.seg(3), entry.param("tab"))
            p == "/proto/me/family-report" -> FamilyReportScreen()
            p == "/proto/me/contact" -> ContactScreen()
            p == "/proto/me/about" -> AboutScreen()
            p == "/proto/account/area" -> AccountAreaScreen()
            p == "/proto/me/partner" -> PartnerScreen()

            p == "/proto/vip" -> VipScreen(entry.param("tier"), entry.param("billing"))

            p == "/proto/stars" -> StarsWalletScreen()
            p == "/proto/stars/records" -> StarRecordsScreen()
            p == "/proto/stars/shop" -> StarShopScreen()
            segs.size == 4 && segs[1] == "stars" && segs[2] == "shop" -> StarProductDetailScreen(entry.seg(3), entry.param("product"))

            p == "/proto/ai-tools" -> AiToolsHubScreen()
            p == "/proto/ai-tools/rewards" -> RewardsScreen()
            p == "/proto/ai-tools/bank" -> BankScreen()

            p == "/proto/chat/pick" -> ChatPickScreen()
            p == "/proto/chat" -> ChatScreen()

            p == "/proto/calendar" -> CalendarScreen()
            p == "/proto/calendar/helper" -> HelperCalendarScreen(entry.param("tab"))

            p == "/proto/parenting" -> ParentingHubScreen()
            p == "/proto/parenting/pregnancy" -> PregnancyHomeScreen()
            p == "/proto/parenting/vomit" -> VomitScreen()
            p == "/proto/parenting/baby-log" -> BabyLogScreen(entry.param("open"))
            p == "/proto/parenting/timeline" -> TimelineScreen()
            p == "/proto/parenting/vaccines" -> VaccinesScreen()
            segs.size == 3 && segs[1] == "parenting" && entry.seg(2) in setOf("kicks", "prep", "todo", "notices", "milestones", "mum-log", "food", "pregcal") -> ParentingSimpleScreen(entry.seg(2))

            p == "/proto/tasks" -> TasksMarketScreen()
            p == "/proto/tasks/mine" -> MyTasksScreen()
            p == "/proto/tasks/pack" -> PackLandingScreen()
            segs.size == 4 && segs[1] == "tasks" && segs[2] == "pack" -> PackLandingScreen()
            segs.size == 5 && segs[1] == "tasks" && segs[2] == "day" && segs[4] == "done" -> TaskDayDoneScreen(entry.seg(3).toIntOrNull() ?: 1)
            segs.size == 4 && segs[1] == "tasks" && segs[2] == "day" -> TaskDayScreen(entry.seg(3).toIntOrNull() ?: 1)
            segs.size == 5 && segs[1] == "tasks" && segs[2] == "pack" && segs[3] == "day" -> TaskDayScreen(entry.seg(4).toIntOrNull() ?: 1)

            p == "/proto/helper" -> HelperHomeScreen()
            p == "/proto/helper/log" -> HelperLogScreen()
            p == "/proto/helper/leave" -> HelperSubScreen("leave")
            p == "/proto/helper/family" -> HelperSubScreen("family")
            p == "/proto/nanny" -> NannyScreen()
            p == "/proto/grandparent" -> GrandparentScreen()
            p == "/proto/driver" -> DriverScreen()
            p == "/proto/staff" -> StaffScreen()
            p == "/proto/sign-in" -> SignInScreen()

            p == "/proto/expert-directory" -> GenericLandingScreen("專家名錄", "精選兒童發展、教育同健康顧問名錄（本地示範頁面）。")
            p == "/proto/test" -> GenericLandingScreen("親子測試", "探索型親子小測試（示範入口）。此路由刻意隱藏全域 TabBar。")
            p == "/proto/experts" -> GenericLandingScreen("專家教學", "專家錄播教學短片專區（本地示範頁面）。")
            p == "/proto/employment" -> GenericLandingScreen("僱傭服務", "姐姐配對與僱傭資訊專區（本地示範頁面）。")
            p == "/proto/travel" -> GenericLandingScreen("親子旅遊", "親子旅行靈感同攻略（本地示範頁面）。")
            p == "/proto/admissions" -> GenericLandingScreen("升學資訊", "幼稚園同小學升學指南（本地示範頁面）。")
            p == "/proto/gala" -> GenericLandingScreen("年度盛會", "Aimeee 年度親子盛會活動介紹（本地示範頁面）。")

            else -> GenericLandingScreen("找不到呢個路由", "路由：${entry.raw}。你可以撳下面連結去目錄或者首頁。")
        }
    }
}
