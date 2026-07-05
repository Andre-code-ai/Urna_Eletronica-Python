from db.connection import get_connection


def get_candidate_by_vote_number(vote_number: int):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name FROM candidates WHERE vote_number = %s",
                (vote_number,)
            )
            return cursor.fetchone()


def register_vote(candidate_id: int) -> None:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO votes (candidate_id) VALUES (%s)",
                (candidate_id,)
            )
        conn.commit()


def register_null_vote() -> None:
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO votes (candidate_id) VALUES (NULL)")
        conn.commit()