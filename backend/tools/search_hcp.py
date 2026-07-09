from langchain_core.tools import tool


@tool
def search_hcp(hcp_name: str):
    """
    Search for a Healthcare Professional (HCP).

    This tool searches the CRM for an HCP and
    returns the available profile information.
    """

    # Dummy response (can later connect to database)
    return {
        "status": "success",
        "message": "HCP found successfully.",
        "hcp": {
            "name": hcp_name,
            "specialization": "Diabetologist",
            "hospital": "Apollo Hospital",
            "city": "Hyderabad",
        },
    }