import re

def text_to_flow(text: str) -> dict:

    nodes = []
    edges = []
    node_id=1

    #Find csv file
    files = re.findall(r'"([^"]+\.csv)"', text)
    if files:
        nodes.append({"id": str(node_id), "type":"SourceCSV", "config": {"path": files[0]}})
        node_id+=1

    #Find filter condition
    condition = re.search(r'(\w+)\s*>\s*(\d+)', text)
    if condition:
        column, number = condition.groups()
        nodes.append(
            {
            "id": str(node_id),
            "type": "Filter",
            "config": {
                "condition": f"pl.col('{column}')>{number}"
                }
        })
        node_id+=1
    
    #Find columns (ex: SELECT name and adress)
    cols = re.search(r'select ([\w\s,]+)', text)
    if cols:
        col_list = [c.strip() for c in re.split(r',|and', cols.group(1)) if c.strip()]
        nodes.append({
            "id": str(node_id),
            "type": "SelectColumns",
            "config": {
                "Columns": col_list
            }
            })
        node_id+=1

    if len(files)>1:
        nodes.append({
            "id": str(node_id),
            "type":"SinkCSV",
            "config":{
                "path":files[-1]
            }
        })
    edges = [{"from_node": str(i), "to_node": str(i+1)} for i in range(1, node_id)]

    return {"nodes": nodes, "edges": edges}


