"""مولّد تلقائياً — مكتبة influxdb لـ APL.

مكتبة influxdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية influxdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFLUXDB_FUNCS = {
    "ينفلوكسدب_ريسولتسيت_نتيجة_ضبط": "influxdb.resultset.ResultSet",
    "ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_بوينت_فروم_كولس_فالس": "influxdb.resultset.ResultSet.point_from_cols_vals",
    "ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_جلب_بوينتس": "influxdb.resultset.ResultSet.get_points",
    "ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_عناصر": "influxdb.resultset.ResultSet.items",
    "ينفلوكسدب_ريسولتسيت_نتيجة_ضبط_مفاتيح": "influxdb.resultset.ResultSet.keys",
    "ينفلوكسدب_سطر_بروتوكول_كوت_ليتيرال": "influxdb.line_protocol.quote_literal",
    "ينفلوكسدب_سطر_بروتوكول_كوت_يدينت": "influxdb.line_protocol.quote_ident",
    "ينفلوكسدب_سطر_بروتوكول_ماك_أسطر": "influxdb.line_protocol.make_lines",
    "ينفلوكسدب_سطر_بروتوكول_ماك_سطر": "influxdb.line_protocol.make_line",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت": "influxdb.client.InfluxDBClient",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_داتاباس": "influxdb.client.InfluxDBClient.drop_database",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_ريتينتيون_بوليسي": "influxdb.client.InfluxDBClient.drop_retention_policy",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_كونتينواوس_كويري": "influxdb.client.InfluxDBClient.drop_continuous_query",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_ميسوريمينت": "influxdb.client.InfluxDBClient.drop_measurement",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أسقط_وسير": "influxdb.client.InfluxDBClient.drop_user",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_أغلق": "influxdb.client.InfluxDBClient.close",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_داتاباس": "influxdb.client.InfluxDBClient.create_database",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_ريتينتيون_بوليسي": "influxdb.client.InfluxDBClient.create_retention_policy",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_كونتينواوس_كويري": "influxdb.client.InfluxDBClient.create_continuous_query",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_إنشاء_وسير": "influxdb.client.InfluxDBClient.create_user",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_احذف_سيريس": "influxdb.client.InfluxDBClient.delete_series",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_اكتب": "influxdb.client.InfluxDBClient.write",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس": "influxdb.client.InfluxDBClient.write_points",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_التير_ريتينتيون_بوليسي": "influxdb.client.InfluxDBClient.alter_retention_policy",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_بينج": "influxdb.client.InfluxDBClient.ping",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جرانت_ادمين_بريفيليجيس": "influxdb.client.InfluxDBClient.grant_admin_privileges",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جرانت_بريفيليج": "influxdb.client.InfluxDBClient.grant_privilege",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_بريفيليجيس": "influxdb.client.InfluxDBClient.get_list_privileges",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس": "influxdb.client.InfluxDBClient.get_list_database",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ريتينتيون_بوليسيس": "influxdb.client.InfluxDBClient.get_list_retention_policies",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_سيريس": "influxdb.client.InfluxDBClient.get_list_series",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كونتينواوس_كويريس": "influxdb.client.InfluxDBClient.get_list_continuous_queries",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ميسوريمينتس": "influxdb.client.InfluxDBClient.get_list_measurements",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_وسيرس": "influxdb.client.InfluxDBClient.get_list_users",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريفوك_ادمين_بريفيليجيس": "influxdb.client.InfluxDBClient.revoke_admin_privileges",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريفوك_بريفيليج": "influxdb.client.InfluxDBClient.revoke_privilege",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ريكويست": "influxdb.client.InfluxDBClient.request",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سويتش_داتاباس": "influxdb.client.InfluxDBClient.switch_database",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سويتش_وسير": "influxdb.client.InfluxDBClient.switch_user",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_سيند_باكيت": "influxdb.client.InfluxDBClient.send_packet",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_ضبط_وسير_باسورد": "influxdb.client.InfluxDBClient.set_user_password",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_فروم_دسن": "influxdb.client.InfluxDBClient.from_dsn",
    "ينفلوكسدب_كلينت_ينفلوكس_DB_كلينت_كويري": "influxdb.client.InfluxDBClient.query",
    "ينفلوكسدب_مقطّع_جسون_لودس": "influxdb.chunked_json.loads",
    "ينفلوكسدب_هيلبير_سيريس_هيلبير": "influxdb.helper.SeriesHelper",
    "ينفلوكسدب_هيلبير_سيريس_هيلبير_كوميت": "influxdb.helper.SeriesHelper.commit",
    "ينفلوكسدب_يكسيبتيونس_ينفلوكس_DB_سيرفير_خطأ": "influxdb.exceptions.InfluxDBServerError",
    "ينفلوكسدب_يكسيبتيونس_ينفلوكس_DB_كلينت_خطأ": "influxdb.exceptions.InfluxDBClientError",
    "ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت": "influxdb.influxdb08.dataframe_client.DataFrameClient",
    "ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_اكتب_بوينتس": "influxdb.influxdb08.dataframe_client.DataFrameClient.write_points",
    "ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_اكتب_بوينتس_ويث_بريسيسيون": "influxdb.influxdb08.dataframe_client.DataFrameClient.write_points_with_precision",
    "ينفلوكسدب_ينفلوكسدب_08_داتافرام_كلينت_بيانات_فرام_كلينت_كويري": "influxdb.influxdb08.dataframe_client.DataFrameClient.query",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت": "influxdb.influxdb08.client.InfluxDBClient",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_داتاباس_ادمين": "influxdb.influxdb08.client.InfluxDBClient.add_database_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_داتاباس_وسير": "influxdb.influxdb08.client.InfluxDBClient.add_database_user",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_أضف_كلوستير_ادمين": "influxdb.influxdb08.client.InfluxDBClient.add_cluster_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_إنشاء_داتاباس": "influxdb.influxdb08.client.InfluxDBClient.create_database",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_إنشاء_ستشيدوليد_احذف": "influxdb.influxdb08.client.InfluxDBClient.create_scheduled_delete",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_بوينتس": "influxdb.influxdb08.client.InfluxDBClient.delete_points",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس": "influxdb.influxdb08.client.InfluxDBClient.delete_database",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس_ادمين": "influxdb.influxdb08.client.InfluxDBClient.delete_database_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_داتاباس_وسير": "influxdb.influxdb08.client.InfluxDBClient.delete_database_user",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_ستشيدوليد_احذف": "influxdb.influxdb08.client.InfluxDBClient.remove_scheduled_delete",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_سيريس": "influxdb.influxdb08.client.InfluxDBClient.delete_series",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_احذف_كلوستير_ادمين": "influxdb.influxdb08.client.InfluxDBClient.delete_cluster_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب": "influxdb.influxdb08.client.InfluxDBClient.write",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس": "influxdb.influxdb08.client.InfluxDBClient.write_points",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_اكتب_بوينتس_ويث_بريسيسيون": "influxdb.influxdb08.client.InfluxDBClient.write_points_with_precision",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_التير_داتاباس_ادمين": "influxdb.influxdb08.client.InfluxDBClient.alter_database_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_التير_داتاباس_وسير": "influxdb.influxdb08.client.InfluxDBClient.alter_database_user",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_داتاباس_قائمة": "influxdb.influxdb08.client.InfluxDBClient.get_database_list",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_داتاباس_وسيرس": "influxdb.influxdb08.client.InfluxDBClient.get_database_users",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس": "influxdb.influxdb08.client.InfluxDBClient.get_list_database",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_داتاباس_ادمينس": "influxdb.influxdb08.client.InfluxDBClient.get_list_database_admins",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_ستشيدوليد_احذف": "influxdb.influxdb08.client.InfluxDBClient.get_list_scheduled_delete",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_سيريس": "influxdb.influxdb08.client.InfluxDBClient.get_list_series",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كلوستير_ادمينس": "influxdb.influxdb08.client.InfluxDBClient.get_list_cluster_admins",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_جلب_قائمة_كونتينواوس_كويريس": "influxdb.influxdb08.client.InfluxDBClient.get_list_continuous_queries",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_بيرميسيون": "influxdb.influxdb08.client.InfluxDBClient.update_permission",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_داتاباس_ادمين_باسورد": "influxdb.influxdb08.client.InfluxDBClient.update_database_admin_password",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_داتاباس_وسير_باسورد": "influxdb.influxdb08.client.InfluxDBClient.update_database_user_password",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_حدّث_كلوستير_ادمين_باسورد": "influxdb.influxdb08.client.InfluxDBClient.update_cluster_admin_password",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_خطأ": "influxdb.influxdb08.client.InfluxDBClientError",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ريكويست": "influxdb.influxdb08.client.InfluxDBClient.request",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_داتاباس": "influxdb.influxdb08.client.InfluxDBClient.switch_database",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_دب": "influxdb.influxdb08.client.InfluxDBClient.switch_db",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سويتش_وسير": "influxdb.influxdb08.client.InfluxDBClient.switch_user",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_سيند_باكيت": "influxdb.influxdb08.client.InfluxDBClient.send_packet",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ضبط_داتاباس_ادمين": "influxdb.influxdb08.client.InfluxDBClient.set_database_admin",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_فروم_دسن": "influxdb.influxdb08.client.InfluxDBClient.from_dsn",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_كويري": "influxdb.influxdb08.client.InfluxDBClient.query",
    "ينفلوكسدب_ينفلوكسدب_08_كلينت_ينفلوكس_DB_كلينت_ونسيت_داتاباس_ادمين": "influxdb.influxdb08.client.InfluxDBClient.unset_database_admin",
    "ينفلوكسدب_ينفلوكسدب_08_مقطّع_جسون_لودس": "influxdb.influxdb08.chunked_json.loads",
    "ينفلوكسدب_ينفلوكسدب_08_هيلبير_سيريس_هيلبير": "influxdb.influxdb08.helper.SeriesHelper",
    "ينفلوكسدب_ينفلوكسدب_08_هيلبير_سيريس_هيلبير_كوميت": "influxdb.influxdb08.helper.SeriesHelper.commit",
}

INFLUXDB_CONSTS = {
    "ينفلوكسدب_سطر_بروتوكول_PY2": "influxdb.line_protocol.PY2",
}

IMPORT_MODULES = ['influxdb', 'influxdb.chunked_json', 'influxdb.client', 'influxdb.exceptions', 'influxdb.helper', 'influxdb.influxdb08.chunked_json', 'influxdb.influxdb08.client', 'influxdb.influxdb08.dataframe_client', 'influxdb.influxdb08.helper', 'influxdb.line_protocol', 'influxdb.resultset']
IMPORT_CHECK = r"(?<![\w.])(?:influxdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFLUXDB_HELP = [
    "# influxdb - مكتبة influxdb للغة APL",
]

_INFLUXDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _influxdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFLUXDB_CONSTS:
        return INFLUXDB_CONSTS[word]
    if word in INFLUXDB_FUNCS:
        return INFLUXDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFLUXDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFLUXDB_TOKEN.sub(_influxdb_replace, text)
