class NoteFactory:
    @staticmethod
    def create_note(title = None, content = None):
        return {
            "title" : title,
            "content" : content
        }

