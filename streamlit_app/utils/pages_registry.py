"""
PeoplePulse AI — Page Registry
=================================
Single source of truth for page metadata: which pages exist, what each
role can access, the display label for each, and the file path Streamlit
uses to route to it.

Phase 4 (Enterprise Modernization Specification): previously split
across two files (ROLE_PAGE_ACCESS and PAGE_LABELS lived in helpers.py;
PAGE_FILE_MAP lived in nav.py), requiring edits in two files to add a
page. All three now live here, unchanged in content — this is a
relocation, not a redesign.
"""

# Pages each role can access (controls sidebar nav rendering and, since
# Phase 1, server-side page authorization via has_access()).
ROLE_PAGE_ACCESS = {
    "CEO/CHRO":       ["overview","workforce","attrition","compensation","recruitment",
                        "performance","diversity","predictive","employee_search",
                        "admin", "ai_insights"],
    "HR Director":    ["overview","workforce","attrition","compensation","recruitment",
                        "performance","diversity","predictive","employee_search","ai_insights"],
    "HRBP":           ["overview","attrition","performance","predictive","employee_search","ai_insights"],
    "Total Rewards":  ["overview","compensation","diversity","ai_insights"],
    "Admin":          ["overview","workforce","attrition","compensation","recruitment",
                        "performance","diversity","predictive","employee_search",
                        "admin","ai_insights"],
}

PAGE_LABELS = {
    "overview":        "📊 Executive Overview",
    "workforce":       "👥 Workforce Analytics",
    "attrition":       "📉 Attrition Intelligence",
    "compensation":    "💰 Compensation Analytics",
    "recruitment":     "🎯 Recruitment Analytics",
    "performance":     "⭐ Performance Analytics",
    "diversity":       "🌐 Diversity Analytics",
    "predictive":      "🤖 Predictive Analytics (AI)",
    "employee_search": "🔍 Employee Search",
    "ai_insights":     "💡 AI Insights",
    "admin":           "⚙️ Admin Panel",
}

PAGE_FILE_MAP = {
    "overview":        "pages/1_Executive_Overview.py",
    "workforce":       "pages/2_Workforce_Analytics.py",
    "attrition":       "pages/3_Attrition_Intelligence.py",
    "compensation":    "pages/4_Compensation_Analytics.py",
    "recruitment":     "pages/5_Recruitment_Analytics.py",
    "performance":     "pages/6_Performance_Analytics.py",
    "diversity":       "pages/7_Diversity_Analytics.py",
    "predictive":      "pages/8_Predictive_Analytics.py",
    "employee_search": "pages/9_Employee_Search.py",
    "ai_insights":      "pages/10_AI_Insights.py",
    "admin":           "pages/11_Admin_Panel.py",
}
