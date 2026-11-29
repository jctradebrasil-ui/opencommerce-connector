import io
import os
from connector.models import Product
from connector.client import MultiPlatformHub
from connector.curator import ProfitCurator
from connector.social import MetaSocialPublisher
from connector.adapters.mercadolivre import MercadoLivreAdapter
from connector.adapters.shopee import ShopeeAdapter
from connector.adapters.amazon import AmazonAdapter
from connector.adapters.magalu import MagaluAdapter
from connector.adapters.aliexpress import AliExpressAdapter
from connector.adapters.shein import SheinAdapter
from connector.adapters.own_store import OwnStoreAdapter

try:
    from dotenv import load_dotenv
    load_dotenv()
    raw_env_file = os.getenv("ENV_FILE", "")
    if raw_env_file:
        load_dotenv(stream=io.StringIO(raw_env_file), override=True)
except ImportError:
    raw_env_file = os.getenv("ENV_FILE", "")
    for line in raw_env_file.splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ[k.strip()] = v.strip()


def _get_env(name: str, default: str = "") -> str:
    value = os.getenv(name, default)
    return value.strip() if isinstance(value, str) else default


def run_automation():
    # 1. Inicializa o Hub que conecta todas as plataformas
    hub = MultiPlatformHub()

    # 2. Lê as credenciais via variáveis de ambiente (nunca hardcoded no código)
    ml_tag = _get_env("ML_MATT_TOOL")
    shopee_id = _get_env("SHOPEE_AFFILIATE_ID") or _get_env("SHOPEE_STOREFRONT_USER")
    amazon_tag = _get_env("AMAZON_TRACKING_ID")
    magalu_slug = _get_env("MAGALU_STORE_SLUG")
    aliexpress_id = _get_env("ALIEXPRESS_TRACKING_ID")
    shein_code = _get_env("SHEIN_AFFILIATE_ID") or _get_env("SHEIN_AFFILIATE_USER")

    # 3. Conecta apenas as plataformas configuradas no ambiente
    if ml_tag:
        hub.add_platform(MercadoLivreAdapter(affiliate_tag=ml_tag))
    else:
        print("[AVISO] ML_MATT_TOOL não configurado; pulando Mercado Livre.")

    if shopee_id:
        hub.add_platform(ShopeeAdapter(affiliate_id=shopee_id))
    else:
        print("[AVISO] SHOPEE_AFFILIATE_ID / SHOPEE_STOREFRONT_USER não configurado; pulando Shopee.")

    if amazon_tag:
        hub.add_platform(AmazonAdapter(associate_tag=amazon_tag))
    else:
        print("[AVISO] AMAZON_TRACKING_ID não configurado; pulando Amazon.")

    if magalu_slug:
        hub.add_platform(MagaluAdapter(store_slug=magalu_slug))
    else:
        print("[AVISO] MAGALU_STORE_SLUG não configurado; pulando Magalu.")

    if aliexpress_id:
        hub.add_platform(AliExpressAdapter(tracking_id=aliexpress_id))
    else:
        print("[AVISO] ALIEXPRESS_TRACKING_ID não configurado; pulando AliExpress.")

    if shein_code:
        hub.add_platform(SheinAdapter(affiliate_code=shein_code))
    else:
        print("[AVISO] SHEIN_AFFILIATE_ID não configurado; pulando SHEIN.")

    # 4. Adiciona seus produtos próprios no mesmo catálogo
    own_store_url = _get_env("OWN_STORE_URL", "https://jctrade.com.br")
    meus_produtos = [
        Product(
            sku="PROPRIO-001",
            name="Kit Skincare Exclusivo",
            price=129.90,
            stock=15,
            product_url=own_store_url,
        )
    ]
    hub.add_platform(OwnStoreAdapter(custom_products=meus_produtos))

    # 5. Busca os mais vendidos e converte todos os links para afiliado
    category = _get_env("SEARCH_CATEGORY", "MLB1246")
    todos_produtos = hub.collect_all(category=category)

    # 6. Filtra apenas os campeões (nota >= 4.7, +100 vendas, comissão >= 8%)
    curador = ProfitCurator(min_rating=4.7, min_sales=100, min_commission=8.0, min_price=35.0)
    campeoes = curador.filter_winners(todos_produtos)

    # 7. Configura divulgação automática para Facebook e Instagram (se tokens existirem)
    meta_token = _get_env("META_ACCESS_TOKEN")
    fb_page_id = _get_env("FB_PAGE_ID")
    ig_user_id = _get_env("IG_USER_ID")
    publish_social = _get_env("PUBLISH_SOCIAL", "false").lower() in ("1", "true", "yes", "sim")

    redes_sociais = None
    if meta_token and (fb_page_id or ig_user_id):
        redes_sociais = MetaSocialPublisher(
            access_token=meta_token,
            fb_page_id=fb_page_id,
            ig_user_id=ig_user_id,
        )

    print(f"Total coletado: {len(todos_produtos)} | Aprovados: {len(campeoes)}")
    for item in campeoes:
        print(f"[{item.source.upper()}] {item.name} - R$ {item.price:.2f} -> {item.affiliate_url}")
        if redes_sociais and publish_social:
            if fb_page_id:
                redes_sociais.post_to_facebook(item)
            if ig_user_id:
                redes_sociais.post_to_instagram(item)


if __name__ == "__main__":
    run_automation()
