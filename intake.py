"""Public intake markup. It ships to production only once its backend is configured."""
import os
from html import escape

# Non-credential build flag; the function independently enforces its configuration and database marker.
ENABLED = os.environ.get('LEAD_INTAKE_ENABLED') == '1'
PREVIEW = os.environ.get('VERCEL_ENV') == 'preview'

COPY = {
 'zh': ('提交你的需求','不用先写方案。三项就够；我们会按你留下的邮箱联系你。','回复邮箱','想让助手帮你做什么？','现在卡在哪里，或者你希望拿到什么？','现在使用的系统（选填）','例如：每天汇总不同系统里的到期事项','例如：不要遗漏已改期的货运记录，并能查到来源','例如：Outlook、企业微信、内部业务系统','请勿填写病历、客户个人信息、密码或机密文件内容。','隐私说明','提交需求','正在提交…','已收到，编号：','暂未确认收到。请重试或直接发邮件给我们。','提交太频繁，请稍后重试或改用邮件。','请检查邮箱，并把任务和期望结果各写至少 4 个字。','此操作与已有提交冲突，请重试。','这是表单预览，收件尚未连接。请勿填写真实资料。','关闭脚本时，请直接发邮件。','联系邮箱'),
 'en': ('Tell us what you need','No proposal required. Three fields are enough; we’ll reply to the email you provide.','Reply email','What should the assistant do?','What is difficult today, or what outcome do you need?','Systems you use (optional)','Example: Summarize deadlines from several systems each morning','Example: Catch changed shipment dates and show where each date came from','Example: Outlook, Teams, a freight or internal system','Do not enter medical records, personal customer information, passwords or confidential files.','Privacy notice','Submit request','Sending…','Request received. Reference: ','We couldn’t confirm receipt. Try again or email us directly.','Too many submissions. Try later or use email.','Check your email and write at least four characters in each required text field.','This request conflicts with an earlier submission. Please retry.','Form preview only. Delivery is not connected. Do not enter real details.','If JavaScript is disabled, please email us directly.','Contact email'),
}

def intake_form(lang):
    if not (ENABLED or PREVIEW):
        return ''
    title, intro, email, task, outcome, systems, tp, op, sp, warn, privacy, submit, sending, success, unavailable, limited, invalid, conflict, preview, nojs, email_label = map(escape, COPY[lang])
    base = '/en/' if lang == 'en' else '/'
    preview_notice = f'<p class="hl-intake-warning">{preview}</p>' if not ENABLED else ''
    return f"""<section class="hl-intake" aria-labelledby="hl-intake-title">
      <h2 id="hl-intake-title">{title}</h2><p>{intro}</p>{preview_notice}
      <form action="/api/leads/" method="post" data-intake data-lang="{lang}" data-enabled="{int(ENABLED)}" data-sending="{sending}" data-success="{success}" data-unavailable="{unavailable}" data-limited="{limited}" data-invalid="{invalid}" data-conflict="{conflict}">
        <label>{email}<input name="email" required type="email" autocomplete="email" maxlength="254"></label>
        <label>{task}<textarea name="task" required minlength="4" maxlength="400" rows="2" placeholder="{tp}"></textarea></label>
        <label>{outcome}<textarea name="outcome" required minlength="4" maxlength="1200" rows="3" placeholder="{op}"></textarea></label>
        <label>{systems}<input name="systems" maxlength="240" placeholder="{sp}"></label>
        <div hidden><label>Company website<input name="company_site" autocomplete="off" tabindex="-1"></label></div>
        <p class="hl-intake-warning">{warn} <a href="{base}privacy/">{privacy}</a></p>
        <button class="hl-biz-button" type="submit" disabled>{submit}</button>
        <p data-intake-status role="status" aria-live="polite"></p>
      </form>
      <noscript><p>{nojs} <a href="mailto:contact@harnessloop.ai">{email_label}</a></p></noscript>
    </section>"""
