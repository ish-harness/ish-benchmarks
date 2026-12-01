function getBackoffDelay(attempt) {
  const base = 500;
  const max = 30000;
  return Math.min(max, Math.random() * (base * Math.pow(2, attempt)));
}