export default async function handler(request, response) {
  if (request.method !== "GET") {
    response.setHeader("Allow", "GET");
    return response.status(405).json({ error: "Method not allowed" });
  }
  const query = new URLSearchParams({
    fresher: "true",
    posted_within_days: "3",
    per_page: "20",
  });
  try {
    const upstream = await fetch(`https://onefresher.com/api/public/v1/jobs?${query}`, {
      headers: { Accept: "application/json", "User-Agent": "NorthstarResumeMatcher/1.0" },
    });
    if (!upstream.ok) {
      return response.status(502).json({ error: "The job feed is temporarily unavailable." });
    }
    const payload = await upstream.json();
    response.setHeader("Cache-Control", "s-maxage=60, stale-while-revalidate=300");
    return response.status(200).json({ onefresher: payload.results || [] });
  } catch {
    return response.status(502).json({ error: "Could not reach the live job feed. Please retry." });
  }
}
