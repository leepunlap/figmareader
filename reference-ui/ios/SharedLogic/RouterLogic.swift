import Foundation

public func activeFor(path: String) -> String {
    let clean = path.split(separator: "?").first.map(String.init) ?? path
    if clean.hasPrefix("/proto/me") || clean.hasPrefix("/proto/stars") || clean.hasPrefix("/proto/vip") {
        return "me"
    }
    if clean.hasPrefix("/proto/tasks") {
        return "task"
    }
    if clean.hasPrefix("/proto/courses") || clean.hasPrefix("/proto/play") || clean.hasPrefix("/proto/matches") || clean.hasPrefix("/proto/search") {
        return "discover"
    }
    if clean.hasPrefix("/proto/calendar") || clean.hasPrefix("/proto/notifications") {
        return "none"
    }
    return "home"
}

public func globalTabVisible(path: String, roleIsFamily: Bool, hasOwnDetailFooter: Bool) -> Bool {
    if !roleIsFamily { return false }
    let clean = path.split(separator: "?").first.map(String.init) ?? path
    if clean == "/proto/sign-in" { return false }
    if clean == "/proto/chat" || clean.hasPrefix("/proto/chat/") || clean.hasPrefix("/proto/talk") { return false }
    let excludedPrefixes = [
        "/proto/helper", "/proto/nanny", "/proto/grandparent", "/proto/driver",
        "/proto/staff", "/proto/teen", "/proto/invite", "/proto/legal", "/proto/test"
    ]
    for prefix in excludedPrefixes where clean.hasPrefix(prefix) {
        return false
    }
    let segments = clean.split(separator: "/").map(String.init)
    let hiddenSegments: Set<String> = ["enroll", "checkout", "pay", "done"]
    if !segments.filter(hiddenSegments.contains).isEmpty {
        return false
    }
    if hasOwnDetailFooter { return false }
    return true
}

public struct ParsedRoute: Equatable {
    public var path: String
    public var params: [String: String]
    public init(path: String, params: [String: String] = [:]) {
        self.path = path
        self.params = params
    }
}

public func parseRoute(_ raw: String) -> ParsedRoute {
    var s = raw.trimmingCharacters(in: .whitespacesAndNewlines)
    if s.hasPrefix("#") { s.removeFirst() }
    if let range = s.range(of: "://") {
        if let url = URL(string: s), let host = url.host {
            let comps = URLComponents(url: url, resolvingAgainstBaseURL: false)
            var params: [String: String] = [:]
            comps?.queryItems?.forEach { params[$0.name] = $0.value ?? "" }
            if host == "proto" {
                return ParsedRoute(path: "/proto" + (url.path.isEmpty ? "" : url.path), params: params)
            }
            return ParsedRoute(path: url.path.isEmpty ? "/" + host : "/" + host + url.path, params: params)
        }
        _ = range
    }
    let parts = s.split(separator: "?", maxSplits: 1).map(String.init)
    let path = parts.first.flatMap { $0.isEmpty ? nil : $0 } ?? "/proto/home"
    var params: [String: String] = [:]
    if parts.count > 1 {
        for pair in parts[1].split(separator: "&") {
            let kv = pair.split(separator: "=", maxSplits: 1).map(String.init)
            let key = kv[0].removingPercentEncoding ?? kv[0]
            let val = kv.count > 1 ? (kv[1].replacingOccurrences(of: "+", with: " ").removingPercentEncoding ?? kv[1]) : ""
            if !key.isEmpty { params[key] = val }
        }
    }
    return ParsedRoute(path: path, params: params)
}

public func navPush(stack: [String], target: String, maxDepth: Int = 30) -> [String] {
    var next = stack
    if next.last == target { return next }
    next.append(target)
    if next.count > maxDepth {
        next.removeFirst(next.count - maxDepth)
    }
    return next
}

public func navPop(stack: [String], fallback: String) -> [String] {
    if stack.count <= 1 { return [fallback] }
    return Array(stack.dropLast())
}

public func navReplaceRoot(target: String) -> [String] {
    return [target]
}

public func routeHasOwnDetailFooter(path: String, params: [String: String] = [:]) -> Bool {
    let clean = path.split(separator: "?").first.map(String.init) ?? path
    if clean.hasPrefix("/proto/courses/course/") && clean.count > "/proto/courses/course/".count { return true }
    if clean.hasPrefix("/proto/play/") && clean != "/proto/play/activities" && !clean.contains("/enroll") {
        return true
    }
    if clean.hasPrefix("/proto/matches/") && !clean.hasPrefix("/proto/matches/orders/") && !clean.hasPrefix("/proto/matches/mine") && !clean.contains("/enroll") {
        let matchId = clean.replacingOccurrences(of: "/proto/matches/", with: "").split(separator: "/").first.map(String.init) ?? ""
        if ["m1", "m2", "m3"].contains(matchId) { return true }
        if matchId == "m4" { return params["state"] == "open" }
        return params["state"] != "ended"
    }
    if clean == "/proto/enroll" { return true }
    return false
}
