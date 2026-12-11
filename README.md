# Northstar — Resume-based job matcher

Northstar reads a visitor-selected resume in the browser, extracts skills, and ranks recent fresher-friendly jobs in India across job domains.

## Live site

https://northstar-fresher-job-matcher.vercel.app

## Deploy with Vercel

1. Import this project folder into Vercel or connect the GitHub repository.
2. Set the project root to this folder. No build command or environment variables are required.
3. Deploy and share the Vercel URL.

The `api/jobs.js` function reads listings from OneFresher's public jobs API. Resume parsing and matching happen in the visitor's browser; the resume file and extracted text are not sent to the job feed or saved by this project. Job cards link to the source listing for application.

## Run locally

On Windows with Python 3 installed, double-click `Start Northstar.bat` and keep the server running while using the page.

## Job listings

The site shows India listings marked fresher-friendly and posted within the last three days, across the categories returned by the feed. Match scores use the resume skills and the listing's available title, category, experience, and summary details.
