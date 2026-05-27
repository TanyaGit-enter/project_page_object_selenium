def test_check_category(category_desk):
    category_desk.open_page()
    category_desk.check_bread_crumb_desk()

def test_list_items(category_desk):
    category_desk.open_page()
    category_desk.list_all_items()

def test_desk_filter(category_desk):
    category_desk.open_page()
    category_desk.filter()
