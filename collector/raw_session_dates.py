from pathlib import Path
import pandas as pd


def resolve_embedded_session_date(frame, filename):
    """Resolve a raw NSE file's session from its embedded DATE1, never its filename."""
    columns = {str(c).strip().upper(): c for c in frame.columns}
    date_col = columns.get("DATE1")
    if date_col is None:
        raise ValueError(f"{filename}: required embedded DATE1 column is missing")
    parsed = pd.to_datetime(
        frame[date_col].astype(str).str.strip(),
        format="%d-%b-%Y",
        errors="coerce",
    )
    if parsed.empty or parsed.isna().any():
        raise ValueError(f"{filename}: DATE1 contains blank or invalid values")
    unique = parsed.dt.normalize().unique()
    if len(unique) != 1:
        raise ValueError(f"{filename}: DATE1 contains more than one session date")
    embedded = pd.Timestamp(unique[0]).normalize()
    filename_date = pd.to_datetime(Path(filename).stem[-8:], format="%d%m%Y", errors="coerce")
    if pd.isna(filename_date):
        raise ValueError(f"{filename}: filename does not contain a valid DDMMYYYY date")
    filename_date = pd.Timestamp(filename_date).normalize()
    return embedded, filename_date, embedded != filename_date
