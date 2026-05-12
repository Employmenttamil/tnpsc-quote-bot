# TNPSC Motivational Quotes Telegram Bot (GitHub Actions Edition)

This project provides a self-contained Python Telegram bot that sends daily Tamil motivational quotes to specified Telegram channels. The quotes are generated using OpenRouter and alternate between two styles: a single motivational quote (Style A) and a quote with empathetic lines acknowledging student struggles (Style B).

This version of the bot is designed to run on GitHub Actions, leveraging its free tier for scheduled execution.

## Features

-   **Daily Quotes**: Sends a fresh motivational quote every morning at 6:00 AM Indian Standard Time (IST).
-   **Alternating Styles**: Switches between two quote styles daily to provide varied encouragement.
-   **Multi-channel Support**: Posts messages to multiple public and private Telegram channels.
-   **OpenRouter Integration**: Uses OpenRouter API for dynamic quote generation.
-   **GitHub Actions Deployment**: Optimized for scheduled execution using GitHub Actions.

## Setup Guide for GitHub Actions

Follow these steps to set up and deploy your Telegram bot using GitHub Actions.

### Step 1: Create a New GitHub Repository

First, you need a GitHub repository to host your bot's code. You can create a new public or private repository. For private repositories, be aware of GitHub Actions' free tier limits (2000 minutes/month).

1.  Go to [GitHub](https://github.com/) and log in to your account.
2.  Click the `+` sign in the top right corner and select `New repository`.
3.  Give your repository a name (e.g., `tnpsc-quotes-bot`).
4.  Choose whether it's `Public` or `Private`.
5.  Click `Create repository`.

### Step 2: Upload Project Files

Now, you need to upload the bot's files to your newly created GitHub repository.

1.  **Clone the repository (recommended)**: If you're familiar with Git, clone the empty repository to your local machine, place the provided files (`main.py`, `channels.json`, `requirements.txt`, `.github/workflows/daily.yml`, `README.md`, `sample_quotes.md`) into the cloned directory, and then push them to GitHub.

    ```bash
    git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
    cd YOUR_REPOSITORY_NAME
    # Copy files here
    git add .
    git commit -m "Initial commit of Telegram bot files"
    git push origin main
    ```

2.  **Upload directly via GitHub UI**: Alternatively, you can upload the files directly through the GitHub website.
    -   Navigate to your repository on GitHub.
    -   Click on `Add file` -> `Upload files`.
    -   Drag and drop all the provided files into the upload area. Make sure to create the `.github/workflows` directory structure for `daily.yml`.
    -   Commit the changes.

### Step 3: Add Repository Secrets

GitHub Actions needs access to your Telegram Bot Token and OpenRouter API Key. These should be stored as GitHub Secrets for security.

1.  In your GitHub repository, go to `Settings`.
2.  In the left sidebar, click on `Secrets and variables` -> `Actions`.
3.  Click on `New repository secret`.
4.  Create the first secret:
    -   **Name**: `BOT_TOKEN`
    -   **Secret**: Paste your Telegram bot token (e.g., `your token`)
    -   Click `Add secret`.
5.  Click on `New repository secret` again.
6.  Create the second secret:
    -   **Name**: `OPENROUTER_API_KEY`
    -   **Secret**: Paste your OpenRouter API key (e.g., `key`)
    -   Click `Add secret`.

### Step 4: Verify the Workflow Appears

After uploading the `.github/workflows/daily.yml` file, GitHub should automatically detect the workflow.

1.  In your GitHub repository, click on the `Actions` tab.
2.  You should see `Daily Motivational Quote Bot` listed under workflows. If not, ensure the `daily.yml` file is correctly placed in the `.github/workflows/` directory.

### Step 5: Manually Trigger the Workflow to Test

It's a good practice to manually run the workflow once to ensure everything is set up correctly and the bot can send messages.

1.  Go to the `Actions` tab in your repository.
2.  Click on `Daily Motivational Quote Bot` in the left sidebar.
3.  On the right side, click on `Run workflow` (usually a dropdown button).
4.  Click the green `Run workflow` button to start the job.
5.  Monitor the execution by clicking on the running workflow. You can see the logs for each step.
6.  Check your Telegram channels to see if the motivational quote was posted.

### Step 6: Confirm Scheduled Runs

The workflow is configured to run daily at 6:00 AM IST. GitHub Actions uses UTC for cron schedules, so `30 0 * * *` corresponds to 00:30 UTC, which is 6:00 AM IST (UTC+5:30).

-   **Cron Note**: While GitHub Actions aims for precise scheduling, there might be slight delays (a few minutes) during peak times due to GitHub's infrastructure load. This is normal and generally doesn't affect the overall functionality.

### Troubleshooting

If your bot isn't working as expected, check the following:

-   **Bot not admin in channel**: For private channels, ensure your Telegram bot is added as an administrator with permission to post messages.
-   **Secret missing or incorrect**: Double-check that `BOT_TOKEN` and `OPENROUTER_API_KEY` secrets are correctly named and contain the right values in your GitHub repository settings.
-   **`channels.json` format**: Ensure `channels.json` is correctly formatted. Public channels should be `@channelusername` and private channels `-100XXXXXXXXX`.
-   **Time zone confusion**: The `daily.yml` cron schedule `30 0 * * *` is set for 00:30 UTC. This translates to 6:00 AM IST. If you need a different time, adjust the cron expression accordingly (e.g., `30 1 * * *` for 7:00 AM IST).
-   **Dependencies**: Check the workflow logs to ensure all Python dependencies from `requirements.txt` were installed successfully.
-   **OpenRouter API issues**: Review the logs for any errors from the OpenRouter API. It might be rate limits or issues with the model. The script includes fallback models, but persistent issues might require checking your OpenRouter account or API key status.

## Project Files

-   `main.py`: The core logic for quote generation, scheduling, and Telegram messaging.
-   `channels.json`: A JSON file listing all Telegram channel IDs and usernames to which messages will be sent.
-   `requirements.txt`: Lists all Python dependencies required for the project.
-   `.github/workflows/daily.yml`: The GitHub Actions workflow definition for daily execution.
-   `README.md`: This deployment guide and project overview.
-   `sample_quotes.md`: A sample file demonstrating the types of quotes the bot generates.

