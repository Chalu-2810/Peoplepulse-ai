"""
PeoplePulse AI — Shared Page-Level Constants
================================================
Consolidates values that were previously duplicated verbatim across
multiple page files with no single source of truth (Phase 5,
Enterprise Modernization Specification).
"""

# Ascending job-level display order used for chart category_orders in
# Compensation Analytics and Diversity Analytics. Starts at L2 (not L1)
# because neither chart used L1 as a category before this consolidation
# — that exclusion is preserved exactly, not changed, by moving the
# list here.
JOB_LEVEL_ORDER = ["L2", "L3", "L4", "L5", "L6", "L7", "L8"]

# ════════════════════════════════════════════════════════════════
# Seniority classifications
# ════════════════════════════════════════════════════════════════
# Phase 5 resolution of the "L6 classification" finding flagged in the
# engineering audit: Workforce Analytics classifies L6 as "Manager" (as
# part of a 3-tier IC/Manager/Exec org-structure breakdown spanning
# L1-L8), while Diversity Analytics classifies L6 as part of "senior
# leadership" (a narrower, binary threshold used for one DEI
# representation metric). These are DELIBERATELY KEPT AS TWO DISTINCT
# CONSTANTS rather than merged into one: they answer different
# questions (org-structure banding vs. senior-leadership
# representation) and each is internally consistent for its own
# purpose. Silently merging them would change either Workforce's
# headcount-mix numbers or Diversity's representation percentage
# without a deliberate product decision to do so — neither this
# refactor nor an automated consolidation is the right place to make
# that call. Both are preserved exactly as each page used them,
# named explicitly here so the distinction is visible and documented
# instead of looking like an unexplained inconsistency.

# Org-structure banding (Workforce Analytics: IC : Manager : Exec mix)
IC_MANAGER_EXEC_BANDS = {
    "IC": ["L1", "L2", "L3", "L4"],
    "Manager": ["L5", "L6"],
    "Exec": ["L7", "L8"],
}

# Senior-leadership threshold for DEI representation reporting
# (Diversity Analytics: % female in senior leadership)
SENIOR_LEADERSHIP_LEVELS = ["L6", "L7", "L8"]
