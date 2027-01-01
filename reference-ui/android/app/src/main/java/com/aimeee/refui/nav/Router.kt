package com.aimeee.refui.nav

import java.net.URLDecoder

data class NavEntry(
    val raw: String,
    val path: String,
    val segments: List<String>,
    val params: Map<String, String>
) {
    fun param(key: String, default: String? = null): String? = params[key] ?: default
    fun seg(index: Int, default: String = ""): String = segments.getOrElse(index) { default }
}

object Router {
    val HIDDEN_PREFIXES = listOf(
        "/proto/talk",
        "/proto/helper",
        "/proto/nanny",
        "/proto/grandparent",
        "/proto/driver",
        "/proto/staff",
        "/proto/teen",
        "/proto/invite",
        "/proto/legal",
        "/proto/test"
    )

    val FOOTER_HIDDEN_SEGMENTS = setOf("enroll", "checkout", "pay", "done")

    fun cleanPath(raw: String): String {
        var s = raw.trim()
        val hashIdx = s.indexOf("#/proto")
        if (hashIdx >= 0) s = s.substring(hashIdx + 1)
        if (s.startsWith("http://") || s.startsWith("https://")) {
            val schemeEnd = s.indexOf("://") + 3
            val slashIdx = s.indexOf('/', schemeEnd)
            s = if (slashIdx >= 0) s.substring(slashIdx) else "/proto/home"
        }
        val qIdx = s.indexOf('?')
        if (qIdx >= 0) s = s.substring(0, qIdx)
        if (!s.startsWith("/")) s = "/$s"
        return if (s.length > 1 && s.endsWith('/')) s.dropLast(1) else s
    }

    fun parseRoute(raw: String): NavEntry {
        val p = cleanPath(raw)
        val qIdx = raw.indexOf('?')
        val params = mutableMapOf<String, String>()
        if (qIdx >= 0) {
            val query = raw.substring(qIdx + 1).substringBefore('#')
            for (pair in query.split('&')) {
                if (pair.isBlank()) continue
                val eq = pair.indexOf('=')
                val k = if (eq >= 0) pair.substring(0, eq) else pair
                val v = if (eq >= 0) pair.substring(eq + 1) else ""
                params[decode(k)] = decode(v)
            }
        }
        return NavEntry(
            raw = raw,
            path = p,
            segments = p.split('/').filter { it.isNotBlank() },
            params = params
        )
    }

    private fun decode(s: String): String =
        runCatching { URLDecoder.decode(s, "UTF-8") }.getOrDefault(s)

    fun activeFor(path: String): String {
        val p = cleanPath(path)
        return when {
            p.startsWith("/proto/me") || p.startsWith("/proto/stars") || p.startsWith("/proto/vip") -> "me"
            p.startsWith("/proto/tasks") -> "task"
            p.startsWith("/proto/courses") || p.startsWith("/proto/play") ||
                p.startsWith("/proto/matches") || p.startsWith("/proto/search") -> "discover"
            p.startsWith("/proto/calendar") || p.startsWith("/proto/notifications") -> "none"
            else -> "home"
        }
    }

    fun globalTabVisible(
        path: String,
        roleIsFamily: Boolean,
        hasOwnDetailFooter: Boolean = false
    ): Boolean {
        if (!roleIsFamily || hasOwnDetailFooter) return false
        val p = cleanPath(path)
        if (p == "/proto/sign-in" || p == "/proto/chat" || p.startsWith("/proto/chat/")) return false
        if (HIDDEN_PREFIXES.any { p == it || p.startsWith("$it/") }) return false
        val segs = p.split('/').filter { it.isNotBlank() }
        if (segs.any { it in FOOTER_HIDDEN_SEGMENTS }) return false
        return true
    }

    fun parentRoute(path: String): String {
        val p = cleanPath(path)
        return when {
            p.startsWith("/proto/courses/course/") -> "/proto/courses"
            p.startsWith("/proto/courses/org/") -> "/proto/courses?tab=org"
            p.startsWith("/proto/play/") && p.endsWith("/enroll") ->
                p.removeSuffix("/enroll")
            p.startsWith("/proto/matches/") && p.endsWith("/enroll") ->
                p.removeSuffix("/enroll")
            p.startsWith("/proto/matches/mine/certs/") -> "/proto/matches/mine/certs"
            p.startsWith("/proto/matches/orders/") -> "/proto/matches/mine"
            p.startsWith("/proto/matches/") -> "/proto/matches"
            p.startsWith("/proto/play/") -> "/proto/play/activities"
            p.startsWith("/proto/schools/") -> "/proto/schools"
            p.startsWith("/proto/me/children/") -> "/proto/me/children"
            p.startsWith("/proto/me/settings/") -> "/proto/me/settings"
            p.startsWith("/proto/me/") -> "/proto/me"
            p.startsWith("/proto/stars/shop/") -> "/proto/stars/shop"
            p.startsWith("/proto/stars/") -> "/proto/stars"
            p.startsWith("/proto/tasks/day/") -> "/proto/tasks/pack"
            p.startsWith("/proto/tasks/") -> "/proto/tasks"
            else -> "/proto/home"
        }
    }

    fun push(stack: List<String>, route: String): List<String> {
        if (route.isBlank()) return stack
        val next = stack + route
        return if (next.size > 60) next.takeLast(60) else next
    }

    fun pop(stack: List<String>): List<String> {
        if (stack.size > 1) return stack.dropLast(1)
        val current = stack.firstOrNull() ?: return listOf("/proto/home")
        val parent = parentRoute(current)
        return if (parent == current) listOf("/proto/home") else listOf(parent)
    }

    fun replace(stack: List<String>, route: String): List<String> {
        if (stack.isEmpty()) return listOf(route)
        return stack.dropLast(1) + route
    }

    fun navigateRoot(route: String): List<String> = listOf(if (route.isBlank()) "/proto/home" else route)
}
