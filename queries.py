def parse_query(df, query):
    query = query.lower()

    if "average" in query and "gender" in query:
        result = df.groupby("gender")[["math score", "reading score", "writing score"]].mean()
        return "text", result

    elif "above" in query and "math" in query:
        result = df[df["math score"] > 80]
        return "text", result

    elif "chart" in query and "gender" in query:
        result = df.groupby("gender")["math score"].mean()
        return "chart", result

    else:
        return "error", None
