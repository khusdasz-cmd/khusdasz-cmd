"""Offline citation review for fictional notices. Python 3.10+."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Notice:
    title: str
    url: str
    text: str
    attachments: tuple[str, ...] = ()


NOTICES = (
    Notice("示例市参保登记指引", "https://example.org/docs/1",
           "登记材料见附件一。", ("附件一：登记材料清单",)),
    Notice("示例市参保登记补充通知", "https://example.org/docs/2", "  "),
    Notice("示例市服务大厅开放日", "https://example.org/docs/3", "详情见公告。"),
)


def search(query, notices=NOTICES):
    terms = query.split()
    return [n for n in notices if terms and all(t in n.title for t in terms)]


def inspect_notice(notice):
    evidence = notice.text.strip()
    return {
        "source": notice.url,
        "quote": evidence or None,
        "attachments": notice.attachments,
        "status": "待人工核验效力" if evidence else "缺少正文，暂停引用并检查解析",
    }


if __name__ == "__main__":
    for item in search("参保 登记"):
        record = inspect_notice(item)
        print(item.title, record["source"])
        if record["quote"]:
            print("原文摘录", record["quote"], *record["attachments"])
        print(record["status"])
