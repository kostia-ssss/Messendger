# Simple Python Messenger (SQLite-based)

This is a small, hackable Python messenger built on top of SQLite.
No networking, no frameworks, no abstractions — just users, messages, and a database.

The goal of the project is learning and experimentation, not production use.

## What this is

- Local message exchange between registered users
- SQLite-backed storage
- Explicit SQL (no ORM)
- Minimal Python code, readable end-to-end

This project exists because many chat examples online either:
- hide everything behind frameworks, or
- jump straight into networking complexity

This stays deliberately simple.

## What this is NOT

- Not a real-time network messenger
- Not secure
- Not scalable
- Not production-ready

And it’s not pretending to be.

## Why it might be interesting

- Clear separation between Python logic and raw SQL
- Easy to reason about message flow and data layout
- Good base for experiments:
  - adding encryption
  - adding networking
  - building a UI
  - replacing SQLite

You can understand the entire project in one sitting.

## Basic usage

Initialize database tables, register users, send messages, retrieve messages.
Timestamps are stored as Unix time and converted on read.

The API is intentionally small.

## Open questions / discussion

- Would you keep raw SQL like this or wrap it in a thin abstraction?
- Is SQLite a good fit here, even for local-only usage?
- What would you extend first: networking, architecture, or UI?

Feedback, criticism, and forks are welcome.

## License

MIT
