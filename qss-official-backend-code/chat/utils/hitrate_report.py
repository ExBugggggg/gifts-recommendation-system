from __future__ import annotations
from io import BytesIO
from typing import Tuple, Optional
from django.db import connection
from django.utils import timezone
from matplotlib import pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages


class ConversationHitRateReport:
    table = "lv_conversation_storage"
    json_key = "selected_recommended_items"  # 可按需改成别的键名

    def __init__(self,
                 table: Optional[str] = None,
                 json_key: Optional[str] = None):
        if table:
            self.table = table
        if json_key:
            self.json_key = json_key

    # --------- 核心统计：返回 (total, hits) ----------
    def count_total_and_hits(self, start, end) -> Tuple[int, int]:
        sql = f"""
        SELECT
          COUNT(*) AS total,
          COUNT(*) FILTER (
            WHERE jsonb_typeof(conversation_json->%s) = 'array'
              AND jsonb_array_length(conversation_json->%s) > 0
          ) AS hits
        FROM {self.table}
        WHERE created_at >= %s AND created_at < %s
        """
        with connection.cursor() as cur:
            cur.execute(sql, [self.json_key, self.json_key, start, end])
            total, hits = cur.fetchone()
        # 注意上面 select 的列顺序是 total, hits
        return int(total or 0), int(hits or 0)

    def compute_hitrate(self, start, end) -> float:
        total, hits = self.count_total_and_hits(start, end)
        return (hits / total) if total else 0.0

    # --------- 生成 PDF（返回 bytes，便于接口直接返回） ----------
    def build_pdf(self, start, end) -> bytes:
        total, hits = self.count_total_and_hits(start, end)
        hitrate = (hits / total) if total else 0.0

        buf = BytesIO()
        with PdfPages(buf) as pdf:
            # Page 1：标题与关键数字
            fig = plt.figure(figsize=(8.27, 11.69))  # A4 竖版
            fig.suptitle("HitRate Report", fontsize=18, y=0.98)
            ax = fig.add_subplot(111); ax.axis("off")

            lines = [
                f"Generated at: {timezone.now():%Y-%m-%d %H:%M:%S %Z}",
                f"Time window : {start}  ~  {end}",
                f"Table       : {self.table}",
                f"JSON key    : {self.json_key}",
                "",
                f"Total conversations : {total}",
                f"Hits (non-empty): {hits}",
                f"HitRate         : {hitrate:.4f}",
            ]
            ax.text(0.08, 0.92, "\n\n".join(lines), va="top", ha="left", fontsize=12)
            pdf.savefig(fig); plt.close(fig)

            # Page 2：极简柱状图（不设置任何颜色/样式）
            fig = plt.figure(figsize=(8, 4.5))
            ax = fig.add_subplot(111)
            ax.bar(["Hit", "No Hit"], [hits, max(total - hits, 0)])
            # ax.set_title("Hit vs No-Hit (count)")
            ax.set_ylabel("Count")
            # 在柱上标注数值
            for i, y in enumerate([hits, max(total - hits, 0)]):
                ax.text(i, y + max(total, 1) * 0.02, str(y), ha="center", va="bottom")
            pdf.savefig(fig); plt.close(fig)

        return buf.getvalue()

    # --------- 可选：保存到文件 ----------
    def save_pdf(self, start, end, path: str) -> str:
        data = self.build_pdf(start, end)
        with open(path, "wb") as f:
            f.write(data)
        return path
