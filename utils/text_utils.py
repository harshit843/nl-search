def normalize(text):
    return text.lower().strip()


def is_employee_query(query):
    query = normalize(query)
    return any(word in query for word in ["employee", "employees", "staff"])


def is_product_query(query):
    query = normalize(query)
    return any(word in query for word in ["product", "products", "item", "items"])


def is_similarity_query(query):
    query = normalize(query)
    return any(word in query for word in ["similar", "like", "related"])


def extract_department(query, departments):
    query = normalize(query)
    for dept in departments:
        if dept.lower() in query:
            return dept
    return None
