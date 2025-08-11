from app.services.departments import classify_department

def test_classify_department_basic():
    assert classify_department("חלב 3%", None) == "חלב וביצים"
    assert classify_department("לחם פרוס", None) == "מאפיה"
    assert classify_department("פסטה 500ג", None) == "מזווה"
    assert classify_department("קולה זירו", None) == "משקאות"
    assert classify_department("XYZ בלתי ידוע", None) == "שונות"
