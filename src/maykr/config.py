from pathlib import Path


class Config:
    """
    All maykr settings live here, change the values below.
    (Nothing is read from ~/.config/maykr anymore.)
    """

    ENTITIES_COUNT: int = 2  # default number of rows per sheet
    OUTPUT_DIRECTORY: str = "~/Documents/test_files/"  # where the files are saved, a "maykr" folder is created inside it

    def __init__(self) -> None:
        self.output_directory: Path = Path(self.OUTPUT_DIRECTORY).expanduser()

        self.number_of_files_to_generate: int = 5

        # rows per sheet
        self.number_of_companies: int = self.ENTITIES_COUNT
        self.number_of_addresses: int = self.ENTITIES_COUNT
        self.number_of_individuals: int = self.ENTITIES_COUNT
        self.number_of_corporate_relationships: int = self.ENTITIES_COUNT
