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


def run_automation():
    # 1. Inicializa o Hub que conecta todas as plataformas
    hub = MultiPlatformHub()

    # 2. Conecta suas contas de afiliado (substitua pelos seus códigos reais)
    hub.add_platform(MercadoLivreAdapter(affiliate_tag="SEU_ID_ML"))
    hub.add_platform(ShopeeAdapter(affiliate_id="SEU_ID_SHOPEE"))
    hub.add_platform(AmazonAdapter(associate_tag="SEU_ID_AMAZON"))
    hub.add_platform(MagaluAdapter(store_slug="SUA_LOJA_MAGALU"))
    hub.add_platform(AliExpressAdapter(tracking_id="SEU_ID_ALIEXPRESS"))
    hub.add_platform(SheinAdapter(affiliate_code="SEU_ID_SHEIN"))

    # 3. Adiciona seus produtos próprios no mesmo catálogo
    meus_produtos = [
        Product(
            sku="PROPRIO-001",
            name="Kit Skincare Exclusivo",
            price=129.90,
            stock=15,
            product_url="https://seusite.com.br"
        )
    ]
    hub.add_platform(OwnStoreAdapter(custom_products=meus_produtos))

    # 4. Busca os mais vendidos e converte todos os links para afiliado
    todos_produtos = hub.collect_all(category="MLB1246")

    # 5. Filtra apenas os campeões (nota >= 4.7, +100 vendas, comissão >= 8%)
    curador = ProfitCurator(min_rating=4.7, min_sales=100, min_commission=8.0, min_price=35.0)
    campeoes = curador.filter_winners(todos_produtos)

    # 6. Prepara a divulgação automática para Facebook e Instagram
    redes_sociais = MetaSocialPublisher(
        access_token="SEU_TOKEN_META",
        fb_page_id="ID_DA_SUA_PAGINA_FB",
        ig_user_id="ID_DO_SEU_INSTAGRAM"
    )

    print(f"Total coletado: {len(todos_produtos)} | Aprovados: {len(campeoes)}")
    for item in campeoes:
        print(f"[{item.source.upper()}] {item.name} - R$ {item.price:.2f} -> {item.affiliate_url}")
        # Quando colocar seus tokens reais acima, ele posta automaticamente:
        redes_sociais.post_to_facebook(item)
        redes_sociais.post_to_instagram(item)


if __name__ == "__main__":
    run_automation()
