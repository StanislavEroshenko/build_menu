def build_menu_tree(items, active_id):
    tree = {}
    children_map = {}

    for item in items:
        tree[item.id] = {
            "item": item,
            "children": [],
            "is_active": item.id == active_id,
            "is_open": False,
        }
        children_map.setdefault(item.parent_id, []).append(item.id)

    for parent_id, child_ids in children_map.items():
        if parent_id in tree:
            for cid in child_ids:
                tree[parent_id]["children"].append(tree[cid])
                
    if active_id in tree:
        node = tree[active_id]
        while node["item"].parent_id:
            parent_id = node["item"].parent_id
            tree[parent_id]["is_open"] = True
            node = tree[parent_id]

    return [tree[i] for i in children_map.get(None, [])]