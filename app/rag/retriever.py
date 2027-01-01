from app.rag.knowledge_base import (
    load_knowledge_base,
)


def retrieve_articles(
    category: str,
    query: str,
    top_k: int = 3,
) -> list[dict]:

    articles = load_knowledge_base()

    category_articles = [
        article
        for article in articles
        if article["category"] == category
    ]

    query_words = set(
        query.lower().split()
    )

    scored_articles = []

    for article in category_articles:

        searchable_text = (
            article["title"]
            + " "
            + article["content"]
        ).lower()

        score = sum(
            1
            for word in query_words
            if word in searchable_text
        )

        scored_articles.append(
            {
                **article,
                "retrieval_score": score,
            }
        )

    scored_articles.sort(
        key=lambda item: item[
            "retrieval_score"
        ],
        reverse=True,
    )

    return scored_articles[:top_k]