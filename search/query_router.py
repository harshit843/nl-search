from search.sql_search import (
    get_all_departments,
    search_employees_by_department
)
from search.vector_search import vector_search
from utils.text_utils import (
    is_employee_query,
    is_product_query,
    is_similarity_query,
    extract_department
)


def route_query(query):
    departments = get_all_departments()
    department = extract_department(query, departments)

    # EMPLOYEE SEARCH
    if is_employee_query(query) and department:
        return {
            "title": f"Employees in {department}",
            "data": search_employees_by_department(department)
        }

    # PRODUCT SIMILARITY SEARCH
    if is_product_query(query) and is_similarity_query(query):
        return {
            "title": "Similar Products",
            "data": vector_search(query)
        }

    return {
        "title": "No matching results",
        "data": []
    }
