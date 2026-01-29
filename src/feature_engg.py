def build_event_text(row):
    return f"""
        Event ID: {row.get('EVENT_ID')}
        Alarm ID: {row.get('ALARM_ID')}
        Category: {row.get('CATEGORY_NAME')}
        Severity: {row.get('SEVERITY')}
        Urgency: {row.get('URGENCY')}
        Priority: {row.get('PRIORITY')}
        Component ID: {row.get('COMPONENT_ID')}
        Location: {row.get('LOCATION')}
        City: {row.get('CITY')}
        Event Status: {row.get('EVENT_STATUS')}
        SOP Document: {row.get('SOP_DOCUMENT_URL')}
        Actions Taken: {row.get('ACTION_TAKEN')}
        Workforce: {row.get('WORKFORCE_NAME')}
        Description: {row.get('DESCRIPTION')}
        """




def add_event_text(df):
    df["event_text"] = df.apply(build_event_text, axis=1)
    return df