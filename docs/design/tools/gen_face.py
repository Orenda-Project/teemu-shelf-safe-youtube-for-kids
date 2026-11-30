# profile picker
def face(bg,fg,kind):
    ears={'a':f'<circle cx="26" cy="28" r="12" fill="{fg}"/><circle cx="74" cy="28" r="12" fill="{fg}"/>','b':f'<path d="M30 20l-8-14 18 8z M70 20l8-14-18 8z" fill="{fg}"/>','c':'','d':f'<circle cx="50" cy="10" r="8" fill="{fg}"/>'}[kind]
    return f'<svg viewBox="0 0 100 100" aria-hidden="true">{ears}<circle cx="50" cy="56" r="38" fill="{fg}"/><circle cx="37" cy="52" r="6.5" fill="#fff"/><circle cx="63" cy="52" r="6.5" fill="#fff"/><circle cx="38" cy="53" r="3.2" fill="#151719"/><circle cx="62" cy="53" r="3.2" fill="#151719"/><path d="M41 68q9 9 18 0" stroke="#151719" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="27" cy="64" r="5" fill="#F2C3B7"/><circle cx="73" cy="64" r="5" fill="#F2C3B7"/></svg>'
P=[('Zara','#AEE7F4','#58EC89','a'),('Ali','#B8F4C9','#FFCB04','b'),('Maryam','#F2C3B7','#C786F2','d'),('Hamza','#A7C2FB','#68AAF9','c')]
