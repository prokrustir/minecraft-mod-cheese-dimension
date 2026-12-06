package pl.maciej.cheesedimension.client;

import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.MobEntityRenderer;
import net.minecraft.client.render.entity.model.BipedEntityModel;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import pl.maciej.cheesedimension.CheeseDimensionMod;
import pl.maciej.cheesedimension.entity.ChurchMouseEntity;

/** Renders the Church Mouse with the humanoid model from {@link ChurchMouseModel}, a bit smaller than a player. */
public class ChurchMouseEntityRenderer
		extends MobEntityRenderer<ChurchMouseEntity, BipedEntityModel<ChurchMouseEntity>> {
	private static final Identifier TEXTURE = CheeseDimensionMod.id("textures/entity/church_mouse.png");
	private static final float SCALE = 0.8f;

	public ChurchMouseEntityRenderer(EntityRendererFactory.Context context) {
		super(context, new BipedEntityModel<>(context.getPart(ChurchMouseModel.LAYER)), 0.4f);
	}

	@Override
	public Identifier getTexture(ChurchMouseEntity entity) {
		return TEXTURE;
	}

	@Override
	protected void scale(ChurchMouseEntity entity, MatrixStack matrices, float amount) {
		matrices.scale(SCALE, SCALE, SCALE);
	}
}
