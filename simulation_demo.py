import json
import streamlit as st
from simulation import EVIDENCE,REFERENCE,SCENARIOS,simulate,compare,export
from app import CONTROLS
from vendor_intelligence import tier
st.title('AI-TPRM | Explainability laboratory')
st.warning('SIMULATION ONLY: fixed synthetic responses; no LLM, API calls or measured AI accuracy.')
scenario=st.selectbox('Demonstration scenario',SCENARIOS)
raw,validated=simulate(scenario)
st.metric('Illustrative vendor tier',tier(dict(sensitive_data=True,privileged_access=False,critical_service=True)))
with st.expander('Synthetic source evidence'):
    st.text(EVIDENCE)
st.subheader('Raw simulated response versus validated findings')
for a,b in zip(raw,validated):
    st.markdown('**'+CONTROLS[a['control']]+'**')
    st.write('Raw:',a['status'],' | Validated:',b['status'])
    st.text(a['quote'])
    st.write(b['reason'])
    if not b['quote']: st.error('Citation rejected or missing')
st.caption('Exact quotation checks establish provenance, not semantic correctness.')
metrics=compare(validated,REFERENCE)
st.subheader('Comparison against fixed reference labels')
a,b,c=st.columns(3)
a.metric('Fixture agreement',f"{metrics['agreement']:.0%}")
b.metric('False assurance',metrics['false_assurance'])
c.metric('Unknown',metrics['unknown'])
st.table(metrics['rows'])
st.caption('Three controls in one constructed case; not a model benchmark.')
st.subheader('Human review')
reviewer=st.text_input('Reviewer identifier (self-reported)')
decisions={k:st.selectbox(v,['unknown','supported','gap'],key=scenario+k) for k,v in CONTROLS.items()}
if reviewer.strip():
    record=export(scenario,decisions,reviewer)
    st.write('Open remediation:',len(record['review']['remediation']))
    st.write('Vendor approval: not granted')
    st.download_button('Export simulation review',json.dumps(record,indent=2),'simulation-review.json')
