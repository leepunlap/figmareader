import com.aimeee.refui.data.FakeData
import com.aimeee.refui.nav.Router
import com.aimeee.refui.state.PureLogic

fun main() {
    var passed = 0
    fun check(name: String, cond: Boolean) {
        if (!cond) throw AssertionError("FAIL: $name")
        passed++
        println("PASS: $name")
    }

    check("activeFor /proto/me", Router.activeFor("/proto/me") == "me")
    check("activeFor /proto/stars/records", Router.activeFor("/proto/stars/records") == "me")
    check("activeFor /proto/vip?tier=svip", Router.activeFor("/proto/vip?tier=svip") == "me")
    check("activeFor /proto/tasks", Router.activeFor("/proto/tasks") == "task")
    check("activeFor /proto/courses", Router.activeFor("/proto/courses?tab=org") == "discover")
    check("activeFor /proto/play/ac1", Router.activeFor("/proto/play/ac1") == "discover")
    check("activeFor /proto/matches/m1", Router.activeFor("/proto/matches/m1") == "discover")
    check("activeFor /proto/search", Router.activeFor("/proto/search") == "discover")
    check("activeFor /proto/calendar", Router.activeFor("/proto/calendar") == "none")
    check("activeFor /proto/calendar/helper", Router.activeFor("/proto/calendar/helper?tab=child-records") == "none")
    check("activeFor /proto/notifications", Router.activeFor("/proto/notifications") == "none")
    check("activeFor /proto/wishes default home", Router.activeFor("/proto/wishes") == "home")
    check("activeFor /proto/home", Router.activeFor("/proto/home") == "home")

    check("tab hidden on /proto/sign-in", !Router.globalTabVisible("/proto/sign-in", true))
    check("tab hidden on /proto/chat", !Router.globalTabVisible("/proto/chat", true))
    check("tab hidden on /proto/chat/pick", !Router.globalTabVisible("/proto/chat/pick", true))
    check("tab hidden on /proto/chat/pick/extra", !Router.globalTabVisible("/proto/chat/pick/extra", true))
    check("tab hidden on /proto/helper", !Router.globalTabVisible("/proto/helper", false))
    check("tab hidden on /proto/staff", !Router.globalTabVisible("/proto/staff", false))
    check("tab hidden on /proto/invite", !Router.globalTabVisible("/proto/invite", true))
    check("tab hidden on /proto/test", !Router.globalTabVisible("/proto/test", true))
    check("tab hidden when non-family role on /proto/me", !Router.globalTabVisible("/proto/me", false))
    check("tab visible on /proto/me for family role", Router.globalTabVisible("/proto/me", true))
    check("tab hidden on enroll path segment", !Router.globalTabVisible("/proto/matches/m1/enroll", true))
    check("tab hidden on done path segment", !Router.globalTabVisible("/proto/tasks/day/1/done", true))
    check("tab hidden when DetailFooter drawn", !Router.globalTabVisible("/proto/courses/course/cs1", true, hasOwnDetailFooter = true))
    check("tab visible on /proto/wishes", Router.globalTabVisible("/proto/wishes", true))
    check("tab visible on /proto/calendar/helper", Router.globalTabVisible("/proto/calendar/helper", true))
    check("tab visible on /proto/vip when no own footer", Router.globalTabVisible("/proto/vip", true))

    var stack = listOf("/proto/home")
    stack = Router.push(stack, "/proto/courses?tab=org")
    val parsed = Router.parseRoute(stack.last())
    check("deep link query tab=org parsed", parsed.path == "/proto/courses" && parsed.param("tab") == "org" && parsed.param("missing", "d") == "d")
    stack = Router.push(stack, "/proto/courses/course/cs1")
    check("back stack push length 3", stack.size == 3)
    stack = Router.pop(stack)
    check("back stack pop returns courses?tab=org", stack.last() == "/proto/courses?tab=org")
    stack = Router.replace(stack, "/proto/matches/m1/enroll")
    check("replace keeps length 2", stack.size == 2 && stack.last() == "/proto/matches/m1/enroll")
    stack = Router.pop(Router.pop(stack))
    check("pop below root falls back safely", stack == listOf("/proto/home"))
    check("navigateRoot resets stack", Router.navigateRoot("/proto/me") == listOf("/proto/me"))

    var wishes = FakeData.wishes.toList()
    val w1Before = wishes.first { it.id == "w1" }.votes
    var votedIds = emptySet<String>()
    var frozen = emptyList<String>()
    val v1 = PureLogic.voteWishReducer(wishes, votedIds, frozen, "w1")
    val v2 = PureLogic.voteWishReducer(v1.list, v1.votedIds, v1.frozenOrder, "w1")
    check("repeat vote increments votes twice (+2)", v2.list.first { it.id == "w1" }.votes == w1Before + 2)
    check("votedIds contains w1 (never un-vote)", "w1" in v2.votedIds)
    check("frozenOrder non-empty after first vote", v2.frozenOrder.isNotEmpty())
    val afterOthersVoted = PureLogic.voteWishReducer(v2.list, v2.votedIds, v2.frozenOrder, "w5")
    val shown = PureLogic.orderedWishes(afterOthersVoted.list, afterOthersVoted.frozenOrder)
    val expectedFrozenIds = afterOthersVoted.frozenOrder.filter { id -> shown.any { it.id == id } }
    check("board row order frozen after repeat votes", shown.map { it.id }.take(expectedFrozenIds.size) == expectedFrozenIds)

    val added = PureLogic.addWishReducer(wishes, "w-new", "自訂新功能", "詳情內容", "new_feature")
    check("addWish prepends valid wish (>=2 chars)", added.first().id == "w-new" && added.size == wishes.size + 1)
    check("addWish rejects <2 char title", PureLogic.addWishReducer(wishes, "x", "A", "", "change") == wishes)
    val shownWithFresh = PureLogic.orderedWishes(added, afterOthersVoted.frozenOrder)
    check("new wish goes top outside frozen order", shownWithFresh.first().id == "w-new")

    var completed = 0
    check("day 2 locked at 0 completed", !PureLogic.isDayUnlocked(2, completed, 7))
    completed = PureLogic.completeDayReducer(completed, 1, 7)
    check("complete day 1 advances progress to 1", completed == 1)
    check("day 2 unlocked after day 1 done", PureLogic.isDayUnlocked(2, completed, 7))
    check("next-day label is 開始第 2 天", PureLogic.nextDayCtaLabel(completed, 7) == "開始第 2 天")
    completed = PureLogic.completeDayReducer(completed, 7, 7)
    check("progress capped at totalDays", completed == 7)
    check("final CTA label at 7/7", PureLogic.nextDayCtaLabel(completed, 7) == "查看 7 天完成狀態")

    val helperLog = PureLogic.appendBabyLogReducer(
        FakeData.babyLogs.toList(), "bl-test-1", "c3", "bottle", 0, "09:45", "樽餵 130 mL", "姐姐 Siti"
    )
    val filtered = PureLogic.filterBabyLogs(helperLog, "c3", 0)
    check("helper log at dayOffset 0 appears for child c3 today", filtered.any { it.id == "bl-test-1" && it.summary == "樽餵 130 mL" })
    check("helper log not in yesterday list", PureLogic.filterBabyLogs(helperLog, "c3", -1).none { it.id == "bl-test-1" })

    val deepRoutes = listOf(
        "/proto/courses/course/cs1",
        "/proto/me/children/c1",
        "/proto/stars/shop/sp1",
        "/proto/matches/m1/enroll",
        "/proto/calendar/helper?tab=child-records",
        "/proto/play/activities",
        "/proto/vip?tier=ssvip&billing=yearly"
    )
    for (r in deepRoutes) {
        val e = Router.parseRoute(r)
        check("deep route parses cleanly: $r", e.path.startsWith("/proto/") && e.segments.first() == "proto")
    }
    check("child-records query param parsed", Router.parseRoute("/proto/calendar/helper?tab=child-records").param("tab") == "child-records")
    check("vip tier & billing params parsed", Router.parseRoute("/proto/vip?tier=ssvip&billing=yearly").let { it.param("tier") == "ssvip" && it.param("billing") == "yearly" })
    check("parent fallback of order detail", Router.parentRoute("/proto/matches/orders/ord1") == "/proto/matches/mine")
    check("cleanPath strips hash and query", Router.cleanPath("#/proto/wishes?view=form") == "/proto/wishes")

    println("ALL $passed LOGIC ASSERTIONS PASSED")
}
