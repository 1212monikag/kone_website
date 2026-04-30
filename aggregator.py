from scrapers.indiamart import fetch as indiamart_fetch
from scrapers.justdial import fetch as justdial_fetch
from scrapers.sulekha import fetch as sulekha_fetch
from scrapers.tradeindia import fetch as tradeindia_fetch
from scrapers.exportersindia import fetch as exportersindia_fetch
from scrapers.yellowpages import fetch as yellowpages_fetch
from scrapers.clickindia import fetch as clickindia_fetch
from scrapers.google_business import fetch as google_fetch
from scrapers.govt_sources import fetch as govt_fetch
from scrapers.associations import fetch as assoc_fetch
from scrapers.manual_import import fetch as manual_fetch

# New Added Sources
from scrapers.linkedin import fetch as linkedin_fetch
from scrapers.naukri import fetch as naukri_fetch
from scrapers.indeed import fetch as indeed_fetch
from scrapers.unstop import fetch as unstop_fetch
from scrapers.monster import fetch as monster_fetch
from scrapers.glassdoor import fetch as glassdoor_fetch
from scrapers.upwork import fetch as upwork_fetch
from scrapers.simplyhired import fetch as simplyhired_fetch
from scrapers.foundit import fetch as foundit_fetch
from scrapers.internshala import fetch as internshala_fetch
from scrapers.workindia import fetch as workindia_fetch
from scrapers.shine import fetch as shine_fetch
from scrapers.timesjob import fetch as timesjobs_fetch
from scrapers.quikrjobs import fetch as quikr_fetch

from scrapers.udaan import fetch as udaan_fetch
from scrapers.apna import fetch as apna_fetch
from scrapers.moglix import fetch as moglix_fetch
from scrapers.ofbusiness import fetch as ofbusiness_fetch
from scrapers.tradefordindia import fetch as tradeford_fetch
from scrapers.flexjobs import fetch as flexjobs_fetch
from scrapers.careerbuilder import fetch as careerbuilder_fetch
from scrapers.wellfound import fetch as wellfound_fetch
from scrapers.nationalcareerservice import fetch as ncs_fetch

from scrapers.amazonbusinessindia import fetch as amazon_fetch
from scrapers.flipkartwholesale import fetch as flipkart_fetch
from scrapers.tatanexarc import fetch as tata_fetch
from scrapers.pepagora import fetch as pepagora_fetch
from scrapers.go4worldbusiness import fetch as go4world_fetch
from scrapers.power2sme import fetch as power2sme_fetch
from scrapers.anar import fetch as anar_fetch
from scrapers.jiomart import fetch as jiomart_fetch
from scrapers.industrybuying import fetch as industrybuying_fetch
from scrapers.bizongo import fetch as bizongo_fetch
from scrapers.smechamberofindia import fetch as sme_fetch
from scrapers.bazara2z import fetch as bazara2z_fetch


def get_all_data(city, keyword):
    data = []

    # Existing Sources
    data += indiamart_fetch(city, keyword)
    data += justdial_fetch(city, keyword)
    data += sulekha_fetch(city, keyword)
    data += tradeindia_fetch(city, keyword)
    data += exportersindia_fetch(city, keyword)
    data += yellowpages_fetch(city, keyword)
    data += clickindia_fetch(city, keyword)
    data += google_fetch(city, keyword)
    data += govt_fetch(city, keyword)
    data += assoc_fetch(city, keyword)
    data += manual_fetch(city, keyword)

    # Job Portals
    data += linkedin_fetch(city, keyword)
    data += naukri_fetch(city, keyword)
    data += indeed_fetch(city, keyword)
    data += unstop_fetch(city, keyword)
    data += monster_fetch(city, keyword)
    data += glassdoor_fetch(city, keyword)
    data += upwork_fetch(city, keyword)
    data += simplyhired_fetch(city, keyword)
    data += foundit_fetch(city, keyword)
    data += internshala_fetch(city, keyword)
    data += workindia_fetch(city, keyword)
    data += shine_fetch(city, keyword)
    data += timesjobs_fetch(city, keyword)
    data += quikr_fetch(city, keyword)

    # Extra Hiring / B2B
    data += udaan_fetch(city, keyword)
    data += apna_fetch(city, keyword)
    data += moglix_fetch(city, keyword)
    data += ofbusiness_fetch(city, keyword)
    data += tradeford_fetch(city, keyword)
    data += flexjobs_fetch(city, keyword)
    data += careerbuilder_fetch(city, keyword)
    data += wellfound_fetch(city, keyword)
    data += ncs_fetch(city, keyword)

    # Business Marketplaces
    data += amazon_fetch(city, keyword)
    data += flipkart_fetch(city, keyword)
    data += tata_fetch(city, keyword)
    data += pepagora_fetch(city, keyword)
    data += go4world_fetch(city, keyword)
    data += power2sme_fetch(city, keyword)
    data += anar_fetch(city, keyword)
    data += jiomart_fetch(city, keyword)
    data += industrybuying_fetch(city, keyword)
    data += bizongo_fetch(city, keyword)
    data += sme_fetch(city, keyword)
    data += bazara2z_fetch(city, keyword)

    return data