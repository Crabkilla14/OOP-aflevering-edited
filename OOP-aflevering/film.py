class Film:
    def __init__(self, title: str, year: int, film_id: int | None = None):
        self.id = film_id
        self.title = title
        self.year = year
        
        
        
    def __str__(self):
        return f"Film: {self.title} ({self.year}) [id: {self.id}]"