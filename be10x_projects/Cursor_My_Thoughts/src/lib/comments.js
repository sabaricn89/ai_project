const store = new Map();

const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export function getComments(slug) {
  return store.get(slug) ?? [];
}

export function addComment(slug, comment) {
  const next = [...getComments(slug), comment];
  store.set(slug, next);
  return next;
}

export function validateComment({ name, email, message }) {
  const errors = {};
  if (!name.trim()) errors.name = "Please share your name.";
  if (!email.trim()) errors.email = "An email helps us write back one day.";
  else if (!emailPattern.test(email.trim())) errors.email = "That email does not look complete.";
  if (!message.trim()) errors.message = "Leave a thought, even a short one.";
  else if (message.trim().length < 8) errors.message = "Give the story a few more words.";
  return errors;
}
