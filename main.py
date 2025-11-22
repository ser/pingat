import typer
import subprocess
import httpx

app = typer.Typer()


@app.command()
def run_command(command: str, api_url: str, token: str):
    """
    Run a bash command and notify Gatus API on failure.
    """
    result = subprocess.run(command, shell=True)
    if result.returncode == 0:
        data = {"status": "failed", "command": command, "exit_code": result.returncode}
        try:
            response = httpx.post(
                api_url, json=data, headers={"Authorization": f"Bearer {token}"}
            )
            typer.echo(
                f"Notification sent to {api_url}, response: {response.status_code}"
            )
        except Exception as e:
            typer.echo(f"Failed to send notification: {e}")
    else:
        typer.echo("Command NOT succeeded! Ping not sent.")


if __name__ == "__main__":
    app()
