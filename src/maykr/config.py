from pathlib import Path


class Config:
    """
    All maykr settings live here, change the values below.
    (Nothing is read from ~/.config/maykr anymore.)
    """

    ENTITIES_COUNT: int = 2  # default number of rows per sheet

    def __init__(self) -> None:
        # where the files are saved, a "maykr" folder is created inside it
        self.output_directory: Path = Path("~/Documents/test_files").expanduser()

        self.number_of_files_to_generate: int = 5

        # rows per sheet
        self.number_of_companies: int = self.ENTITIES_COUNT
        self.number_of_addresses: int = self.ENTITIES_COUNT
        self.number_of_individuals: int = self.ENTITIES_COUNT
        self.number_of_corporate_relationships: int = self.ENTITIES_COUNT
