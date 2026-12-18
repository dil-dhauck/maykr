from enum import Enum

import typer

from maykr.environments import variables_aws_qa, variables_deqa21, variables_derg11, variables_aws_regression
from maykr.make_file import MakeFile

app = typer.Typer()


class Env(str, Enum):
    derg11 = "derg011"
    deqa21 = "deqa021"
    awsreg = "awsreg"
    awsqa = "awsqa"


VARIABLES = {
    Env.derg11: variables_derg11,
    Env.deqa21: variables_deqa21,
    Env.awsreg: variables_aws_regression,
    Env.awsqa: variables_aws_qa
}


# only one command and no @app.callback(), so typer runs it directly:
#   maykr deqa021 --company
@app.command()
def create(
    env: Env,
    company: bool = typer.Option(False, "--company", help="Company Data sheet"),
    address: bool = typer.Option(False, "--address", help="New Addresses sheet"),
    individual: bool = typer.Option(False, "--individual", help="Individuals sheet"),
    appointment: bool = typer.Option(
        False, "--appointment", help="Appointments sheet (+ Company Data and Individuals with mandatory columns)"
    ),
    corporate_relationship: bool = typer.Option(
        False, "--corporate-relationship", help="Corporate Relationships sheet (+ Company Data with mandatory columns)"
    ),
    share_class: bool = typer.Option(
        False, "--share-class", help="Share Classes sheet (+ Company Data with mandatory columns)"
    ),
) -> None:
    """Generate files for an environment. Without any --<entity> flag every sheet is created."""
    entities = []
    if company:
        entities.append("companies")
    if address:
        entities.append("addresses")
    if individual:
        entities.append("individuals")
    if appointment:
        entities.append("appointments")
    if corporate_relationship:
        entities.append("corporate_relationships")
    if share_class:
        entities.append("share_classes")

    MakeFile(VARIABLES[env], env.value).generate_files(entities)


if __name__ == "__main__":
    app()
