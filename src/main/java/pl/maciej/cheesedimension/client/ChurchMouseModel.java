package pl.maciej.cheesedimension.client;

import net.minecraft.client.model.Dilation;
import net.minecraft.client.model.ModelData;
import net.minecraft.client.model.ModelPartBuilder;
import net.minecraft.client.model.ModelPartData;
import net.minecraft.client.model.ModelTransform;
import net.minecraft.client.model.TexturedModelData;
import net.minecraft.client.render.entity.model.BipedEntityModel;
import net.minecraft.client.render.entity.model.EntityModelLayer;
import pl.maciej.cheesedimension.CheeseDimensionMod;

/**
 * Model layer of the Church Mouse: the standard humanoid (biped) model plus big round ears, a snout,
 * a flat black cap, a tail and a long cassock that reaches the ground. The 64x64 texture uses the
 * biped layout in the top half; the extra parts use the space below it (see the uv coordinates and
 * tools/generate_church_mouse_texture.py).
 */
public class ChurchMouseModel {
	public static final EntityModelLayer LAYER =
			new EntityModelLayer(CheeseDimensionMod.id("church_mouse"), "main");

	public static TexturedModelData getTexturedModelData() {
		ModelData data = BipedEntityModel.getModelData(Dilation.NONE, 0.0f);
		ModelPartData root = data.getRoot();

		ModelPartData head = root.getChild("head");
		ModelPartBuilder ear = ModelPartBuilder.create()
				.uv(0, 32).cuboid(-2.5f, -2.5f, -0.5f, 5.0f, 5.0f, 1.0f);
		head.addChild("left_ear", ear, ModelTransform.of(5.5f, -7.0f, 0.0f, 0.0f, 0.0f, 0.3f));
		head.addChild("right_ear", ear, ModelTransform.of(-5.5f, -7.0f, 0.0f, 0.0f, 0.0f, -0.3f));
		head.addChild("snout",
				ModelPartBuilder.create().uv(12, 32).cuboid(-1.5f, 0.0f, -2.0f, 3.0f, 2.0f, 2.0f),
				ModelTransform.pivot(0.0f, -3.0f, -4.0f));
		// Flat clerical cap between the ears.
		head.addChild("cap",
				ModelPartBuilder.create().uv(0, 42).cuboid(-4.0f, -2.0f, -4.0f, 8.0f, 2.0f, 8.0f, new Dilation(0.4f)),
				ModelTransform.pivot(0.0f, -8.0f, 0.0f));

		ModelPartData body = root.getChild("body");
		// The cassock hangs from the waist to the feet; the legs move inside it.
		body.addChild("cassock",
				ModelPartBuilder.create().uv(32, 42).cuboid(-4.5f, 0.0f, -2.5f, 9.0f, 14.0f, 5.0f),
				ModelTransform.pivot(0.0f, 8.0f, 0.0f));
		// Negative pitch bends the tail (which points backwards, +z) downwards.
		body.addChild("tail",
				ModelPartBuilder.create().uv(22, 32).cuboid(-0.5f, -0.5f, 0.0f, 1.0f, 1.0f, 8.0f),
				ModelTransform.of(0.0f, 20.0f, 2.5f, -0.7f, 0.0f, 0.0f));

		return TexturedModelData.of(data, 64, 64);
	}

	private ChurchMouseModel() {
	}
}
