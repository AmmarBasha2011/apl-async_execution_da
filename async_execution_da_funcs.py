"""مولّد تلقائياً — مكتبة async_execution_da لـ APL.

مكتبة async_execution_da للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_execution_da، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_EXECUTION_DA_FUNCS = {
    "اسينك_يكسيكوتيون_دا_موديلس_تراد_بوك_تراد_بوك": "async_execution_da.models.trade_book.TradeBook",
    "اسينك_يكسيكوتيون_دا_موديلس_تراد_بوك_تراد_بوك_حدّث": "async_execution_da.models.trade_book.TradeBook.update",
    "اسينك_يكسيكوتيون_دا_موديلس_تراد_بوك_تراد_بوك_سوبسكريب": "async_execution_da.models.trade_book.TradeBook.subscribe",
    "اسينك_يكسيكوتيون_دا_موديلس_تراد_ريكورد_تراد_ريكورد": "async_execution_da.models.trade_record.TradeRecord",
    "اسينك_يكسيكوتيون_دا_موديلس_تراد_ريكورد_تراد_ريكورد_فروم_ابي": "async_execution_da.models.trade_record.TradeRecord.from_api",
    "اسينك_يكسيكوتيون_دا_موديلس_كابيتال_معلومات_كابيتال_معلومات": "async_execution_da.models.capital_info.CapitalInfo",
    "اسينك_يكسيكوتيون_دا_موديلس_كابيتال_معلومات_كابيتال_معلومات_إلى_جسون": "async_execution_da.models.capital_info.CapitalInfo.to_json",
    "اسينك_يكسيكوتيون_دا_موديلس_كابيتال_معلومات_كابيتال_معلومات_فروم_ابي": "async_execution_da.models.capital_info.CapitalInfo.from_api",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك": "async_execution_da.models.order_book.OrderBook",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_إنشاء_فوتور": "async_execution_da.models.order_book.OrderBook.create_future",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_جلب_حسب_سيستيم_نو": "async_execution_da.models.order_book.OrderBook.get_by_system_no",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_جلب_حسب_لوكال": "async_execution_da.models.order_book.OrderBook.get_by_local",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_جلب_حسب_وردير_نو": "async_execution_da.models.order_book.OrderBook.get_by_order_no",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_حدّث_ستاتوس": "async_execution_da.models.order_book.OrderBook.update_status",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_حدّث_سيستيم_نو": "async_execution_da.models.order_book.OrderBook.update_system_no",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_حدّث_وردير_نو": "async_execution_da.models.order_book.OrderBook.update_order_no",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_حمّل_يكسيستينج_وردير": "async_execution_da.models.order_book.OrderBook.load_existing_order",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_ريجيستير_لوكال_وردير": "async_execution_da.models.order_book.OrderBook.register_local_order",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_ريجيكت_فوتور": "async_execution_da.models.order_book.OrderBook.reject_future",
    "اسينك_يكسيكوتيون_دا_موديلس_وردير_بوك_وردير_بوك_ريسولف_فوتور": "async_execution_da.models.order_book.OrderBook.resolve_future",
    "اسينك_يكسيكوتيون_دا_وتيلس_وقت_وتيلس_سجل": "async_execution_da.utils.time_utils.log",
    "اسينك_يكسيكوتيون_دا_وتيلس_وقت_وتيلس_نو_نص": "async_execution_da.utils.time_utils.now_str",
}

ASYNC_EXECUTION_DA_CONSTS = {
}

IMPORT_MODULES = ['async_execution_da', 'async_execution_da.models.capital_info', 'async_execution_da.models.order_book', 'async_execution_da.models.trade_book', 'async_execution_da.models.trade_record', 'async_execution_da.utils.time_utils']
IMPORT_CHECK = r"(?<![\w.])(?:async_execution_da)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_EXECUTION_DA_HELP = [
    "# async_execution_da - مكتبة async_execution_da للغة APL",
]

_ASYNC_EXECUTION_DA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_execution_da_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_EXECUTION_DA_CONSTS:
        return ASYNC_EXECUTION_DA_CONSTS[word]
    if word in ASYNC_EXECUTION_DA_FUNCS:
        return ASYNC_EXECUTION_DA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_EXECUTION_DA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_EXECUTION_DA_TOKEN.sub(_async_execution_da_replace, text)
