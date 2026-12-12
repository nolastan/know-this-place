# Short names for the commands people run by hand. Each is one line of
# python3 news/tools/routine.py; that file's docstring has the rest.
.PHONY: news-start news-stop news-run

# Walk the news archive backlog until `make news-stop` (or Ctrl-C).
news-start:
	python3 news/tools/routine.py backfill --continuous

# Ask a running news-start to stop after the window it is on.
news-stop:
	python3 news/tools/routine.py stop

# One whole daily news run, now.
news-run:
	python3 news/tools/routine.py run
