class Errors: 
    def github_request():
        return Exception("[-] ERROR In get_latest_github_tag_no_browser_download: request and parsing json failed.")
    def gitlab_request():
        return Exception("[-] ERROR In get_latest_gitlab: request and parsing json failed.")
    def gitlab_not_found():
        return Exception("[-] ERROR gitlab repository not found.")

    def connection_error(repo, status_code, message):
        """TODO: Implement this function"""
        return Exception(f"[-] ERROR: Connection error for {repo}. Status code: {status_code}. Message: {message}")