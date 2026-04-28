# claude_rpo

A Node.js project using the Anthropic Claude Agent SDK.

## Setup

### 1. Install dependencies

```bash
npm install
```

### 2. Configure your API key

Copy the example environment file and add your Anthropic API key:

```bash
cp .env.example .env
```

Then edit `.env` and replace `your-api-key` with your actual key:

```
ANTHROPIC_API_KEY=your-api-key
```

Get your API key from the [Anthropic Console](https://console.anthropic.com/).

### 3. Load the environment

The `ANTHROPIC_API_KEY` environment variable must be set before running the application:

```bash
export ANTHROPIC_API_KEY=your-api-key
```

Or use a tool like [`dotenv`](https://www.npmjs.com/package/dotenv) to load it from `.env` automatically.

> **Note:** Never commit your `.env` file or API key to version control.
