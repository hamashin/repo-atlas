-- スクリーンショットが無い Web サービスを Slack に知らせた記録 (同じリポジトリを何度も知らせないため)
CREATE TABLE IF NOT EXISTS screenshot_notices (
    name        TEXT PRIMARY KEY,
    notified_at TEXT NOT NULL
);
