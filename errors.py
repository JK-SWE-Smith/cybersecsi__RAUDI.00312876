class Errors:

    def github_request():
        """Handle GitHub request errors"""
        raise Exception("GitHub request failed")

    def gitlab_request():
        """Handle GitLab request errors"""
        raise Exception("GitLab request failed")

    def gitlab_not_found():
        """Handle GitLab not found errors"""
        raise Exception("GitLab resource not found")

    def connection_error(repo, status_code, message):
        """Handle connection errors with repository, status code, and message"""
        raise Exception(f"Connection error for {repo}: {status_code} - {message}")