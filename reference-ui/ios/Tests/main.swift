import Foundation

var assertionCount = 0
var failures: [String] = []

func check(_ condition: Bool, _ message: String) {
    assertionCount += 1
    if condition {
        print("PASS [\(assertionCount)]: \(message)")
    } else {
        failures.append(message)
        print("FAIL [\(assertionCount)]: \(message)")
    }
}

check(activeFor(path: "/proto/home") == "home", "home activeFor home")
check(activeFor(path: "/proto/me/settings") == "me", "/proto/me/settings activeFor me")
check(activeFor(path: "/proto/stars/shop/sp1") == "me", "stars shop activeFor me")
check(activeFor(path: "/proto/vip?tier=vip") == "me", "vip activeFor me ignoring query")
check(activeFor(path: "/proto/tasks") == "task", "tasks activeFor task")
check(activeFor(path: "/proto/courses") == "discover", "courses activeFor discover")
check(activeFor(path: "/proto/play/ac1") == "discover", "play detail activeFor discover")
check(activeFor(path: "/proto/matches/m1") == "discover", "matches activeFor discover")
check(activeFor(path: "/proto/search") == "discover", "search activeFor discover")
check(activeFor(path: "/proto/calendar") == "none", "calendar activeFor none")
check(activeFor(path: "/proto/calendar/helper") == "none", "calendar/helper activeFor none")
check(activeFor(path: "/proto/notifications") == "none", "notifications activeFor none")
check(activeFor(path: "/proto/wishes") == "home", "wishes falls through to home default")
check(activeFor(path: "/proto/parenting/vomit") == "home", "parenting falls through to home default")

check(globalTabVisible(path: "/proto/wishes", roleIsFamily: true, hasOwnDetailFooter: false) == true, "wishes shows global tab bar per PO-039")
check(globalTabVisible(path: "/proto/calendar/helper", roleIsFamily: true, hasOwnDetailFooter: false) == true, "helper parent board shows global tab bar")
check(globalTabVisible(path: "/proto/chat", roleIsFamily: true, hasOwnDetailFooter: false) == false, "chat hides global tab bar")
check(globalTabVisible(path: "/proto/chat/pick", roleIsFamily: true, hasOwnDetailFooter: false) == false, "chat/pick hides global tab bar")
check(globalTabVisible(path: "/proto/sign-in", roleIsFamily: true, hasOwnDetailFooter: false) == false, "sign-in hides global tab bar")
check(globalTabVisible(path: "/proto/helper", roleIsFamily: true, hasOwnDetailFooter: false) == false, "helper shell hides parent tab bar")
check(globalTabVisible(path: "/proto/helper/log", roleIsFamily: true, hasOwnDetailFooter: false) == false, "helper log hides parent tab bar")
check(globalTabVisible(path: "/proto/staff", roleIsFamily: true, hasOwnDetailFooter: false) == false, "staff shell hides parent tab bar")
check(globalTabVisible(path: "/proto/invite/records", roleIsFamily: true, hasOwnDetailFooter: false) == false, "invite records hides global tab bar")
check(globalTabVisible(path: "/proto/matches/m1/enroll", roleIsFamily: true, hasOwnDetailFooter: false) == false, "enroll segment hides global tab bar")
check(globalTabVisible(path: "/proto/home", roleIsFamily: false, hasOwnDetailFooter: false) == false, "non-family role mode hides global tab bar")
check(globalTabVisible(path: "/proto/play/ac1", roleIsFamily: true, hasOwnDetailFooter: true) == false, "own DetailFooter hides global tab bar")

let parsed1 = parseRoute("/proto/calendar/helper?tab=child-records")
check(parsed1.path == "/proto/calendar/helper" && parsed1.params["tab"] == "child-records", "parseRoute query params")
let parsed2 = parseRoute("#/proto/courses?tab=org")
check(parsed2.path == "/proto/courses" && parsed2.params["tab"] == "org", "parseRoute hash prefix and query")
let parsed3 = parseRoute("/proto/wishes?title=%E5%AD%B8%E6%A0%A1")
check(parsed3.params["title"] == "學校", "parseRoute percent decoding")

var st = navReplaceRoot(target: "/proto/home")
st = navPush(stack: st, target: "/proto/courses")
st = navPush(stack: st, target: "/proto/courses/course/cs1")
check(st.count == 3 && st.last == "/proto/courses/course/cs1", "navPush appends routes")
st = navPop(stack: st, fallback: "/proto/home")
check(st == ["/proto/home", "/proto/courses"], "navPop drops last")
st = navPop(stack: ["/proto/home"], fallback: "/proto/home")
check(st == ["/proto/home"], "navPop on root falls back safely")
let stAfterTab = navReplaceRoot(target: "/proto/me")
check(stAfterTab == ["/proto/me"], "navReplaceRoot resets tab stack")

var vs = WishVoteState()
vs = applyVote(wishId: "w2", visibleOrderedIds: ["w6", "w4", "w3", "w1", "w2"], state: vs)
let votesAfterFirst = vs.voteCounts["w2"] ?? 0
vs = applyVote(wishId: "w2", visibleOrderedIds: ["w1"], state: vs)
check(votesAfterFirst == 1 && (vs.voteCounts["w2"] ?? 0) == 2, "repeat votes always increment count")
check(vs.votedIds.contains("w2"), "votedIds keeps voted id (never un-votes)")
check(vs.frozenOrder == ["w6", "w4", "w3", "w1", "w2"], "first vote freezes board order once")
let frozenDisplay = wishDisplayOrder(naturalOrder: ["w2", "w6", "w4", "w3", "w1"], frozenOrder: vs.frozenOrder)
check(frozenDisplay.last == "w2" && frozenDisplay.count == 5, "frozen order ignores vote count reordering of frozen items")
let withNew = wishDisplayOrder(naturalOrder: ["wnew", "w6", "w4", "w3", "w1", "w2"], frozenOrder: vs.frozenOrder)
check(withNew.first == "wnew", "new wish not in frozen order goes to top")

let logicItems = [
    WishLogicItem(id: "a", kind: "new_feature", votes: 10),
    WishLogicItem(id: "b", kind: "change", votes: 40),
    WishLogicItem(id: "c", kind: "new_feature", votes: 25)
]
check(filteredSortedWishIds(items: logicItems, kindFilter: "all", sort: "top") == ["b", "c", "a"], "default top sort orders by votes desc")
check(filteredSortedWishIds(items: logicItems, kindFilter: "new_feature", sort: "latest") == ["a", "c"], "kind filter new_feature with latest order")

check(shouldShowOutcomesBadge(outcomesHeading: nil) == false, "PO-044 outcomes badge hidden when nil")
check(shouldShowOutcomesBadge(outcomesHeading: "   ") == false, "PO-044 outcomes badge hidden when blank")
check(shouldShowOutcomesBadge(outcomesHeading: "學習成果") == true, "outcomes badge shown when non-empty")
check(shouldShowReluctanceChip() == true, "D5 owner ruling: reluctance chip always shown even when refusal nil")
check(reluctanceBodyText(refusal: nil) == "唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。", "D5 owner ruling: standard fallback text when refusal nil")
check(reluctanceBodyText(refusal: "自訂拒絕提示") == "自訂拒絕提示", "D5 owner ruling: server refusal text used when non-empty")
check(nextDayLabel(completedDays: 0) == "開始第 1 天", "nextDayLabel for 0 completed")
check(nextDayLabel(completedDays: 3) == "開始第 4 天", "nextDayLabel for 3 completed")
check(nextDayLabel(completedDays: 7) == "查看 7 天完成狀態", "nextDayLabel for 7 completed")
check(taskProgressLabel(completedDays: 2) == "目前進度 2/7", "taskProgressLabel 2/7")
check(taskDayUnlocked(day: 1, completedDays: 0) && !taskDayUnlocked(day: 2, completedDays: 0), "day unlock progression")

check(jan2027WeekdayIndex(day: 1) == 4 && jan2027WeekdayLabel(day: 1) == "五", "Jan 1 2027 is Friday (Monday-first index 4)")
check(jan2027WeekdayLabel(day: 31) == "日", "Jan 31 2027 is Sunday")
let wMinus1 = helperWeekDays(weekOffset: -1)
let w0 = helperWeekDays(weekOffset: 0)
let w1 = helperWeekDays(weekOffset: 1)
check(wMinus1.first?.day == 21 && wMinus1.last?.day == 27, "helper week -1 Dec 21–27")
check(w0.first?.day == 28 && w0.first?.month == 12 && w0.last?.day == 3 && w0.last?.month == 1, "helper week 0 Dec 28–Jan 3")
check(w1.first?.day == 4 && w1.last?.day == 10, "helper week 1 Jan 4–10")
check(relativeDayLabel(dayOffset: 0) == "今日・1月1日" && relativeDayLabel(dayOffset: -2) == "前日・12月30日", "relativeDayLabel mapping")

let vc = vomitSummaryCounts(dayOffsets: [0, 0, -1, -1, -2, -3, -4, -5, -6])
check(vc.today == 2 && vc.week == 9, "vomitSummaryCounts computes today and 7-day totals")

if failures.isEmpty {
    print("\nALL LOGIC TESTS PASSED: \(assertionCount) assertions")
    exit(0)
} else {
    print("\nLOGIC TESTS FAILED: \(failures.count) of \(assertionCount)")
    exit(1)
}
