from src.tools import BaseTool


class FileReaderTool(BaseTool):
    name = "file_reader"
    description = "Read the contents of a file. Input: file path."

    def run(self, path: str) -> str:
        try:
            with open(path) as f:
                return f.read()
        except Exception as e:
            return f"Error: {e}"
