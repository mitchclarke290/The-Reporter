const parts = new Intl.DateTimeFormat("en-US", {
  timeZone: "America/New_York",
  weekday: "short",
  day: "numeric",
  month: "numeric",
  year: "numeric",
}).formatToParts(new Date());
const get = (type) => parts.find((part) => part.type === type).value;
const weekday = get("weekday");
const day = Number(get("day"));
const stamp = `${get("year")}-${String(get("month")).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
let cycle = null;
if (weekday === "Fri" && day >= 6 && day <= 14) cycle = "monthly";
if (weekday === "Fri" && day >= 20 && day <= 28) cycle = "biweekly";
const previous = trigger.state || {};
if (!cycle || previous.lastFired === stamp) {
  json({ fire: false, state: { ...previous, lastChecked: stamp } });
} else {
  const windowNote = cycle === "monthly"
    ? "Report window: the previous calendar month. Use the monthly doc ids."
    : "Report window: the 1st through the 14th of the current month, compared against the previous 14 days. Use the biweekly doc ids.";
  json({
    fire: true,
    message: `Reporter cycle: ${cycle} on ${stamp}. ${windowNote} Ask Mitchell to update the client sheet and reply in C0C8YKRT73J when it is current. Do not pull metrics or replace docs until he does.`,
    state: { lastFired: stamp, cycle },
  });
}
