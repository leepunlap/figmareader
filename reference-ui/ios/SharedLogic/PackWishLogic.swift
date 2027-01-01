import Foundation

public struct WishVoteState: Equatable {
    public var votedIds: Set<String>
    public var frozenOrder: [String]
    public var voteCounts: [String: Int]

    public init(votedIds: Set<String> = [], frozenOrder: [String] = [], voteCounts: [String: Int] = [:]) {
        self.votedIds = votedIds
        self.frozenOrder = frozenOrder
        self.voteCounts = voteCounts
    }
}

public func applyVote(wishId: String, visibleOrderedIds: [String], state: WishVoteState) -> WishVoteState {
    var next = state
    next.voteCounts[wishId, default: 0] += 1
    next.votedIds.insert(wishId)
    if next.frozenOrder.isEmpty {
        next.frozenOrder = visibleOrderedIds
    }
    return next
}

public func wishDisplayOrder(naturalOrder: [String], frozenOrder: [String]) -> [String] {
    if frozenOrder.isEmpty { return naturalOrder }
    let frozenSet = Set(frozenOrder)
    let newOnes = naturalOrder.filter { !frozenSet.contains($0) }
    let existingSet = Set(naturalOrder)
    let keptFrozen = frozenOrder.filter { existingSet.contains($0) }
    return newOnes + keptFrozen
}

public struct WishLogicItem: Equatable {
    public var id: String
    public var kind: String
    public var votes: Int
    public var isThisMonth: Bool
    public init(id: String, kind: String, votes: Int, isThisMonth: Bool = true) {
        self.id = id
        self.kind = kind
        self.votes = votes
        self.isThisMonth = isThisMonth
    }
}

public func filteredSortedWishIds(
    items: [WishLogicItem],
    kindFilter: String,
    sort: String,
    onlyThisMonth: Bool = false,
    frozenOrder: [String] = []
) -> [String] {
    let filtered = items.filter { item in
        let kindOK: Bool
        switch kindFilter {
        case "new_feature": kindOK = item.kind == "new_feature"
        case "change": kindOK = item.kind == "change"
        default: kindOK = true
        }
        return kindOK && (!onlyThisMonth || item.isThisMonth)
    }
    let natural: [String]
    if sort == "latest" {
        natural = filtered.map { $0.id }
    } else {
        natural = filtered.sorted { $0.votes > $1.votes }.map { $0.id }
    }
    return wishDisplayOrder(naturalOrder: natural, frozenOrder: frozenOrder)
}

public func shouldShowOutcomesBadge(outcomesHeading: String?) -> Bool {
    guard let h = outcomesHeading?.trimmingCharacters(in: .whitespacesAndNewlines) else { return false }
    return !h.isEmpty
}

public func shouldShowReluctanceChip() -> Bool {
    return true
}

public func reluctanceBodyText(refusal: String?) -> String {
    let standard = "唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。"
    guard let r = refusal?.trimmingCharacters(in: .whitespacesAndNewlines), !r.isEmpty else { return standard }
    return r
}

public func nextDayLabel(completedDays: Int, totalDays: Int = 7) -> String {
    if completedDays >= totalDays {
        return "查看 \(totalDays) 天完成狀態"
    }
    return "開始第 \(completedDays + 1) 天"
}

public func taskProgressLabel(completedDays: Int, totalDays: Int = 7) -> String {
    let clamped = max(0, min(completedDays, totalDays))
    return "目前進度 \(clamped)/\(totalDays)"
}

public func taskDayUnlocked(day: Int, completedDays: Int) -> Bool {
    return day <= completedDays + 1
}

public func jan2027WeekdayIndex(day: Int) -> Int {
    return (4 + (day - 1)) % 7
}

public func jan2027WeekdayLabel(day: Int) -> String {
    let names = ["一", "二", "三", "四", "五", "六", "日"]
    return names[jan2027WeekdayIndex(day: day)]
}

public struct WeekDayCell: Equatable {
    public var month: Int
    public var day: Int
    public var weekdayIndex: Int
    public init(month: Int, day: Int, weekdayIndex: Int) {
        self.month = month
        self.day = day
        self.weekdayIndex = weekdayIndex
    }
}

public func helperWeekDays(weekOffset: Int) -> [WeekDayCell] {
    var cal = Calendar(identifier: .gregorian)
    cal.timeZone = TimeZone(identifier: "Asia/Hong_Kong") ?? .current
    let base = cal.date(from: DateComponents(year: 2026, month: 12, day: 28)) ?? Date()
    return (0..<7).map { i in
        let d = cal.date(byAdding: .day, value: weekOffset * 7 + i, to: base) ?? base
        let comps = cal.dateComponents([.month, .day], from: d)
        return WeekDayCell(month: comps.month ?? 1, day: comps.day ?? 1, weekdayIndex: i)
    }
}

public func helperWeekRangeLabel(weekOffset: Int) -> String {
    let days = helperWeekDays(weekOffset: weekOffset)
    guard let first = days.first, let last = days.last else { return "" }
    if first.month == last.month {
        return "\(first.month)月\(first.day)日–\(last.month)月\(last.day)日"
    }
    return "\(first.month)月\(first.day)日–\(last.month)月\(last.day)日"
}

public func relativeDayLabel(dayOffset: Int) -> String {
    switch dayOffset {
    case 0: return "今日・1月1日"
    case -1: return "昨日・12月31日"
    case -2: return "前日・12月30日"
    default:
        if dayOffset < -2 { return "前日・12月30日" }
        return "今日・1月1日"
    }
}

public func vomitSummaryCounts(dayOffsets: [Int]) -> (today: Int, week: Int) {
    let today = dayOffsets.filter { $0 == 0 }.count
    let week = dayOffsets.filter { $0 <= 0 && $0 >= -6 }.count
    return (today, week)
}
