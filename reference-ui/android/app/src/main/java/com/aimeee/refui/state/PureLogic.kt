package com.aimeee.refui.state

import com.aimeee.refui.data.BabylogsItem
import com.aimeee.refui.data.WishesItem

enum class RedeemResult { SUCCESS, INSUFFICIENT, UNAVAILABLE }

data class VoteOutcome(
    val list: List<WishesItem>,
    val votedIds: Set<String>,
    val frozenOrder: List<String>
)

object PureLogic {

    fun baseSortedWishIds(list: List<WishesItem>, sortByVotes: Boolean, monthOnly: Boolean): List<String> {
        val filtered = if (monthOnly) list.filter { it.isThisMonth } else list
        val ordered = if (sortByVotes) filtered.sortedByDescending { it.votes } else filtered
        return ordered.map { it.id }
    }

    fun voteWishReducer(
        list: List<WishesItem>,
        votedIds: Set<String>,
        frozenOrder: List<String>,
        id: String,
        sortByVotes: Boolean = true,
        monthOnly: Boolean = false
    ): VoteOutcome {
        if (list.none { it.id == id }) return VoteOutcome(list, votedIds, frozenOrder)
        val nextFrozen = if (frozenOrder.isNotEmpty()) frozenOrder
            else baseSortedWishIds(list, sortByVotes, monthOnly)
        val updated = list.map { w -> if (w.id == id) w.copy(votes = w.votes + 1) else w }
        return VoteOutcome(
            list = updated,
            votedIds = votedIds + id,
            frozenOrder = nextFrozen
        )
    }

    fun orderedWishes(
        list: List<WishesItem>,
        frozenOrder: List<String>,
        sortByVotes: Boolean = true,
        monthOnly: Boolean = false
    ): List<WishesItem> {
        val filtered = if (monthOnly) list.filter { it.isThisMonth } else list
        if (frozenOrder.isEmpty()) {
            return if (sortByVotes) filtered.sortedByDescending { it.votes } else filtered
        }
        val byId = filtered.associateBy { it.id }
        val fresh = filtered.filter { it.id !in frozenOrder }.let {
            if (sortByVotes) it.sortedByDescending { w -> w.votes } else it
        }
        val held = frozenOrder.mapNotNull { byId[it] }
        return fresh + held
    }

    fun addWishReducer(
        list: List<WishesItem>,
        id: String,
        title: String,
        detail: String,
        kind: String,
        status: String = "collecting"
    ): List<WishesItem> {
        val cleanTitle = title.trim()
        if (cleanTitle.length < 2) return list
        val item = WishesItem(
            id = id,
            kind = kind,
            title = cleanTitle,
            detail = detail.trim(),
            status = status,
            votes = 1,
            eta = "",
            isThisMonth = true
        )
        return listOf(item) + list
    }

    fun completeDayReducer(completedCount: Int, day: Int, totalDays: Int = 7): Int {
        return (maxOf(completedCount, day)).coerceIn(0, totalDays)
    }

    fun isDayUnlocked(day: Int, completedCount: Int, totalDays: Int = 7): Boolean {
        return day <= (completedCount + 1).coerceAtMost(totalDays)
    }

    fun nextDayCtaLabel(completedCount: Int, totalDays: Int = 7): String {
        return if (completedCount < totalDays) "開始第 ${completedCount + 1} 天" else "查看 ${totalDays} 天完成狀態"
    }

    fun filterBabyLogs(logs: List<BabylogsItem>, childId: String, dayOffset: Int): List<BabylogsItem> {
        return logs.filter { it.childId == childId && it.dayOffset == dayOffset }
    }

    fun appendBabyLogReducer(
        logs: List<BabylogsItem>,
        id: String,
        childId: String,
        kind: String,
        dayOffset: Int,
        timeLabel: String,
        summary: String,
        byLabel: String
    ): List<BabylogsItem> {
        return logs + BabylogsItem(
            id = id,
            childId = childId,
            kind = kind,
            dayOffset = dayOffset,
            timeLabel = timeLabel,
            summary = summary,
            byLabel = byLabel
        )
    }
}
