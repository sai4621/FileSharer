# FileSharer

A lightweight file sharing server built with Node.js, Express, MongoDB, and EJS. Upload a file and receive a shareable download link.

## Tech Stack

- **Backend** — Node.js, Express
- **Database** — MongoDB (via Mongoose)
- **Templating** — EJS
- **File handling** — Multer

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/sai4621/FileSharer.git
cd FileSharer

# 2. Install dependencies
npm install

# 3. Set up environment
export DATABASE_URL=mongodb://localhost:27017/filesharer
export PORT=3000

# 4. Start the server
npm run devStart
```

Open `http://localhost:3000` to access the upload form.

## Features

- Upload any file through a simple web form
- Receive a unique URL for sharing the uploaded file
- Files stored locally in an `uploads/` directory
- MongoDB tracks file metadata
